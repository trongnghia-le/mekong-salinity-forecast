"""Deviation D7 (docs/protocol.md; owner, 08/12/2026; after scoring, during revision for SERRA). Two checks that
answer foreseeable reviewer questions. Neither changes a model, a pre-registered metric or a verdict.

(a) Probabilistic ("dressed") benchmarks. The official forecast and persistence are single values, so H3 compares a
    probabilistic forecast with deterministic ones. Here each is turned into a probability by its own past errors:
    for test season s, e = log1p(y) - log1p(f) over all rows of seasons < s with both values (the information a
    forecaster had at issue time, as for the models' training), and P(y > 4) = share of e with
    expm1(log1p(f) + e) > 4, clipped to [0.01, 0.99] like the models' probabilities. Sensitivity: errors in g/L
    (y - f). The relative economic value (REV) areas and Brier scores use the same rows, C/L grid and paired
    bootstrap over issue dates as scripts/run_core_b.py (same seed, so the resamples are identical; checked).

(b) Coverage under dependence. Conformal coverage assumes exchangeable scores; salinity is autocorrelated in time
    and space. Coverage of the H2 interval (lo_cqr/hi_cqr) by month of issue, by distance-to-mouth group, per
    station, and the miss rate after a miss at the same station in the previous dekad (pairs of issue dates at most
    12 days apart).

Run:  python -I -X utf8 scripts/run_d7_checks.py      writes results/core_b/d7_*.csv and d7_summary.md
"""
import os, sys
import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import run_core_b as rc  # noqa: E402

OUT = rc.OUT
DESIGNS = ("forward", "loso", "lopo")
MODELS = ("hgb", "qr")
C4 = np.log1p(4.0)


def dressed_prob(test, pool, col, scale):
    """P(y > 4) for the deterministic forecast in `col`, dressed with its errors in `pool` (scale 'log' or 'gl')."""
    pool = pool[pool[col].notna() & pool.y_smax_next.notna()]
    f = test[col].to_numpy(float)
    if scale == "log":
        e = np.log1p(pool.y_smax_next.to_numpy(float)) - np.log1p(pool[col].to_numpy(float))
        p = (e[None, :] > (C4 - np.log1p(f))[:, None]).mean(1)
    else:
        e = pool.y_smax_next.to_numpy(float) - pool[col].to_numpy(float)
        p = (e[None, :] > (4.0 - f)[:, None]).mean(1)
    p = np.clip(p, 0.01, 0.99)
    p[np.isnan(f)] = np.nan
    return p, len(e)


def add_dressed(pred, feat):
    """Adds p_<name> columns; returns pred and the pool sizes."""
    pred = pred.copy()
    sizes = []
    key = ["issue_date", "station"]
    for s in rc.TEST_SEASONS:
        m = (pred.test_season == s).to_numpy()
        pool = feat[feat.season < s]
        for name, col, scale in (("doff", "bench_official", "log"), ("doff_gl", "bench_official", "gl"),
                                 ("dper", "bench_persist", "log")):
            p, n = dressed_prob(pred.loc[m], pool, col, scale)
            pred.loc[m, f"p_{name}"] = p
            sizes.append(dict(test_season=s, benchmark=name, n_pool=n))
    return pred, pd.DataFrame(sizes)


FC = ("model", "doff", "doff_gl", "dper")


def rowsums(d):
    y = d.y_obs.to_numpy(float)
    e4 = y > 4
    om = d.bench_official.notna().to_numpy()
    cols = {"N": om, "E": e4 & om}
    probs = {"model": d.p_gt4.to_numpy(float), **{f: d[f"p_{f}"].to_numpy(float) for f in FC[1:]}}
    for f, p in probs.items():
        act = p[:, None] > rc.PGRID[None, :]
        for k in range(len(rc.PGRID)):
            cols[f"h_{f}_{k}"] = act[:, k] & e4 & om
            cols[f"f_{f}_{k}"] = act[:, k] & ~e4 & om
        cols[f"bs_{f}"] = np.where(om, (np.nan_to_num(p) - e4) ** 2, 0.0)
    o = d.bench_official.to_numpy(float)
    cols["h_off"], cols["f_off"] = (o > 4) & e4 & om, (o > 4) & ~e4 & om
    return pd.DataFrame({k: np.asarray(v, float) for k, v in cols.items()}, index=d.index)


def areas(T):
    """REV areas over C/L 0.1-0.9 (same definition as run_core_b.metrics) and Brier scores; T: dict of arrays."""
    N, E = T["N"], T["E"]
    A, idx = rc.PGRID[rc.AMASK], np.flatnonzero(rc.AMASK)
    M = {}
    with np.errstate(all="ignore"):
        for f in FC:
            V = np.stack([rc.value(T[f"h_{f}_{k}"], T[f"f_{f}_{k}"], rc.PGRID[k], E, N) for k in idx], -1)
            M[f"rev_area_{f}"] = np.trapz(V, A, axis=-1)
            M[f"brier4_{f}"] = T[f"bs_{f}"] / N
        V = np.stack([rc.value(T["h_off"], T["f_off"], a, E, N) for a in A], -1)
        M["rev_area_official"] = np.trapz(V, A, axis=-1)
        for f in FC[1:]:
            M[f"rev_diff_model_minus_{f}"] = M["rev_area_model"] - M[f"rev_area_{f}"]
            M[f"brier4_diff_model_minus_{f}"] = M["brier4_model"] - M[f"brier4_{f}"]
        M["rev_diff_doff_minus_official"] = M["rev_area_doff"] - M["rev_area_official"]
    return M


def boot(pred):
    """Bootstrap identical to run_core_b.score: issue dates resampled within season, same seed and draw order."""
    rs = rowsums(pred)
    C = list(rs.columns)
    rs["season"], rs["date"] = pred.test_season.to_numpy(), pred.issue_date.to_numpy()
    S = rs.groupby(["season", "date"])[C].sum()
    lev = S.index.get_level_values(0)
    seasons = sorted(set(lev))
    rng = np.random.default_rng(rc.SEED)
    Ws = {}
    for s in seasons:
        D = int((lev == s).sum())
        W = np.zeros((rc.B, D))
        np.add.at(W, (np.arange(rc.B)[:, None], rng.integers(0, D, (rc.B, D))), 1)
        Ws[s] = W
    out = []
    for scope in seasons + ["pooled"]:
        m = np.ones(len(S), bool) if scope == "pooled" else (lev == scope)
        Sm = S.to_numpy()[m]
        W = np.hstack([Ws[s] for s in seasons]) if scope == "pooled" else Ws[scope]
        tot = lambda X: {c: X[:, i] for i, c in enumerate(C)}
        pt, bs = areas(tot(Sm.sum(0)[None, :])), areas(tot(W @ Sm))
        for k in pt:
            v = bs[k][np.isfinite(bs[k])]
            lo, hi = np.percentile(v, [2.5, 97.5])
            out.append(dict(scope=str(scope), metric=k, estimate=float(pt[k][0]), ci_lo=lo, ci_hi=hi))
    return out


def coverage(pred):
    d = pred.copy()
    d["cov"] = ((d.lo_cqr <= d.y_obs) & (d.y_obs <= d.hi_cqr)).astype(float)
    d["month"] = d.issue_date.str[5:7].astype(int)
    rows = []
    for by in ("month", "dist_group", "test_season"):
        for k, g in d.groupby(by):
            rows.append(dict(stratum=by, level=str(k), n=len(g), coverage=g["cov"].mean()))
    st = d.groupby("station")["cov"].agg(["mean", "size"])
    rows += [dict(stratum="station", level="min", n=int(st["size"].sum()), coverage=st["mean"].min()),
             dict(stratum="station", level="median", n=int(st["size"].sum()), coverage=st["mean"].median()),
             dict(stratum="station", level="max", n=int(st["size"].sum()), coverage=st["mean"].max()),
             dict(stratum="station", level="n_below_0.80", n=len(st), coverage=float((st["mean"] < 0.8).sum())),
             dict(stratum="station", level="n_below_0.70", n=len(st), coverage=float((st["mean"] < 0.7).sum()))]
    d["date"] = pd.to_datetime(d.issue_date)
    d = d.sort_values(["station", "date"])
    prev_miss = d.groupby(["station", "test_season"])["cov"].shift(1)
    gap = d.groupby(["station", "test_season"])["date"].diff().dt.days
    ok = prev_miss.notna() & (gap <= 12)
    miss = 1 - d["cov"]
    rows += [dict(stratum="serial", level="miss_rate_all_pairs", n=int(ok.sum()), coverage=miss[ok].mean()),
             dict(stratum="serial", level="miss_rate_after_miss", n=int((ok & (prev_miss == 0)).sum()),
                  coverage=miss[ok & (prev_miss == 0)].mean()),
             dict(stratum="serial", level="miss_rate_after_hit", n=int((ok & (prev_miss == 1)).sum()),
                  coverage=miss[ok & (prev_miss == 1)].mean())]
    return rows


def main():
    feat = rc.load_features()
    pred_all = pd.read_csv(os.path.join(OUT, "predictions.csv"), low_memory=False)
    ref = pd.read_csv(os.path.join(OUT, "bootstrap_ci.csv"))
    B, Cv, sizes = [], [], None
    for design in DESIGNS:
        for model in MODELS:
            pred = pred_all[(pred_all.design == design) & (pred_all.variant == "main") & (pred_all.model == model)]
            pred, sizes = add_dressed(pred, feat)
            for r in boot(pred):
                B.append(dict(design=design, model=model, **r))
            for r in coverage(pred):
                Cv.append(dict(design=design, model=model, **r))
            # self-check: model and official REV areas and their difference reproduce run_core_b exactly
            got = {r["metric"]: r for r in B if r["design"] == design and r["model"] == model and r["scope"] == "pooled"}
            # (Brier scores here use the paired rows only, 731 of 732 forward rows, so they are not compared.)
            for mine, theirs in (("rev_area_model", "rev_area_model"), ("rev_area_official", "rev_area_official"),
                                 ("rev_diff_model_minus_doff", None)):
                if theirs is None:
                    continue
                t = ref[(ref.design == design) & (ref.variant == "main") & (ref.model == model) &
                        (ref.scope == "pooled") & (ref.metric == theirs)].iloc[0]
                g = got[mine]
                assert np.allclose([g["estimate"], g["ci_lo"], g["ci_hi"]], [t.estimate, t.ci_lo, t.ci_hi],
                                   rtol=1e-4), (design, model, mine, g, t.to_dict())
    B, Cv = pd.DataFrame(B), pd.DataFrame(Cv)
    B.to_csv(os.path.join(OUT, "d7_dressed_benchmarks.csv"), index=False, float_format="%.6g")
    Cv.to_csv(os.path.join(OUT, "d7_coverage_strata.csv"), index=False, float_format="%.6g")
    sizes.to_csv(os.path.join(OUT, "d7_dressing_pool_sizes.csv"), index=False)

    f = lambda r: f"{r.estimate:.3f} [{r.ci_lo:.3f}, {r.ci_hi:.3f}]"
    L = ["# D7 checks (scripts/run_d7_checks.py)", "",
         "Self-check passed: model and official REV areas (estimates and CIs) reproduce bootstrap_ci.csv. Brier scores "
         "here are on the rows with an official forecast (paired), so they differ slightly from metrics.csv.", "",
         "## (a) Dressed benchmarks, 4 g/L, pooled, C/L 0.1-0.9", "",
         "| design | model | REV area model | official (deterministic) | dressed official (log) | dressed official (g/L) "
         "| dressed persistence | model minus dressed official | Brier model | Brier dressed official | Brier diff |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for (design, model), g in B[B.scope == "pooled"].groupby(["design", "model"], sort=False):
        r = {m: f(x) for m, x in g.set_index("metric").iterrows()}
        L.append(f"| {design} | {model} | {r['rev_area_model']} | {r['rev_area_official']} | {r['rev_area_doff']} | "
                 f"{r['rev_area_doff_gl']} | {r['rev_area_dper']} | {r['rev_diff_model_minus_doff']} | "
                 f"{r['brier4_model']} | {r['brier4_doff']} | {r['brier4_diff_model_minus_doff']} |")
    L += ["", "Per season (forward, hgb): model minus dressed official REV area", ""]
    for _, x in B[(B.design == "forward") & (B.model == "hgb") & (B.metric == "rev_diff_model_minus_doff")].iterrows():
        L.append(f"- {x.scope}: {f(x)}")
    L += ["", "Dressing pool sizes (rows of earlier seasons): " +
          ", ".join(f"{r.test_season} {r.benchmark} {r.n_pool}" for r in sizes.itertuples()), "",
          "## (b) Coverage of the CQR 90% interval by stratum", "",
          "| design | model | stratum | level | n | value |", "|---|---|---|---|---|---|"]
    for r in Cv.itertuples():
        L.append(f"| {r.design} | {r.model} | {r.stratum} | {r.level} | {r.n} | {r.coverage:.3f} |")
    with open(os.path.join(OUT, "d7_summary.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(L) + "\n")
    print("\n".join(L[:20]))


if __name__ == "__main__":
    main()
