# Novelty re-check of 8 November 2026 (window since 2026-11-02)

Continues docs/background/novelty_recheck_2026-11-03.md (rows up to 229). All searches ran on 2026-11-08. Every statement is a search-scope statement, not a fact about the literature. No manuscript or repository file was edited except this one. User-Agent `mekong-salinity-novelty-check/1.0`, no email in any request, at least 1.2 s between requests. Raw responses: scratchpad `novelty1108/raw/` (session scratchpad, not in the repo).

**Important deviation.** The OpenAlex filter `from_created_date` is refused on the free plan (HTTP 429 "Plan upgrade required: part of daily sync, Member+ plans"). All OpenAlex rows below use `from_publication_date:2026-11-01` instead. This is broader on publication date but misses works with an older publication date that were indexed only now (e.g. a journal article whose "publication date" is earlier). Crossref and Zenodo used creation date as asked.

## 1. Query log (continuing from row 230)

| # | Engine | Query / filter | Total | Screened | Relevant |
|---|---|---|---|---|---|
| 230 | OpenAlex works, from_publication_date 2026-11-01 | search "salinity forecast" | 161 | top 50 | 0 new (owner's own Zenodo code release 10.5281/zenodo.23923297, created 3 Nov, appears; the rest soil, ocean, oil) |
| 231 | OpenAlex | "salinity prediction Mekong" | 12 | 12 | 0 |
| 232 | OpenAlex | "salt intrusion forecast" | 14 | 14 | 0 (GRL 10.1029/2026gl122717 on intrusion seasonality, Pamlico estuary, opened via Crossref, row 263: climate-change modelling, not a forecast) |
| 233 | OpenAlex | "conformal prediction salinity" | 30 | 30 | 0 (all off-topic: medicine, materials, seismic) |
| 234 | OpenAlex | `salinity "economic value"` | 45 | 45 | 0 |
| 235 | OpenAlex | "seasonal forecast sowing rice salinity" | 4 | 4 | 0 |
| 236 | Crossref, from-created-date 2026-11-02 | "salinity forecast" | 156 | top 50 | 0 |
| 237 | Crossref | "salinity Mekong" | 122 | top 50 | 0 (groundwater preprint rs-11584104, farm income, social-capital preprints: off-topic) |
| 238 | Crossref | "salt intrusion prediction" | 2769 | top 50 | 0 |
| 239 | Crossref | "conformal salinity" | 171 | top 50 | 0 |
| 240 | Zenodo, mostrecent, created since 2026-11-02 | "salinity" | 83 | newest 25 | 0 |
| 241 | Zenodo | "Mekong salinity" | 83 | newest 25 | 0 (the query returned the same 83 as row 240, so the Mekong term did not narrow it; treat as weak) |
| 242-250 | Crossref query.author + query.bibliographic "salinity", since 2026-11-02 | Nguyen Phuoc Cong; Downes; Huynh Vuong Thu Minh; Tran Van Ty; Nguyen Hoa Thanh Thi; Nguyen Dam Quoc Huy; Doan Van Binh; Kantoush; Apel | 0-1 each | all | 0 (the one hit each for "Tran Van Ty" and "Doan Van Binh" is a Sargassum paper, spurious). Weak method; superseded by row 257 |
| 251 | Crossref query.bibliographic | HCMUNRE title "hybrid deep learning ... reconstructing incomplete daily river salinity records ..." (all dates) | n/a | top 5 | 0: still not indexed. Top hits are Discover AI 2025 10.1007/s44163-025-00336-3 (Predicting salinity levels in the Mekong delta: ML and DL models; 2025, not new, check it is in the 02/11 list) |
| 252-256 | OpenAlex, filter cites:<id> + from_publication_date 2026-11-01 | citers of Cong 18(19) W7214191557; Cong 18(10) W7161829978; RSASE W7214602809; Apel 2020 W2982230088; Tran 2025 W4407121263 (IDs resolved first by DOI, 5 lookups) | 0 each | all | 0 |
| 257 | OpenAlex works, authorships.author.id (12 IDs: Nguyen Phuoc Cong, Downes, Huynh Vuong Thu Minh, Sudhir Kumar Singh, Nguyen Dam Quoc Huy, Truong An Nguyen, Tran Thi Kim, Kieu Ngoc Le, Durand-Morat, Nguyen N.T. Nguyen, Bairagi, Ty V. Tran), from 2026-11-01 | | 1 | 1 | 0 (conservation-valuation dataset, off-topic) |
| 258 | Zenodo single record | 23497554 (HCMUNRE reconstruction) | | opened | unchanged: created and updated 2026-10-20, version 1.0 |
| 259 | Zenodo single record | 23923297 | | opened | the owner's own v1.0-submission code release, created 2026-11-03 |
| 260 | OpenAlex, sort date desc, from 2026-11-01 | "Mekong salinity" | 23 | 23 | 0 |
| 261 | OpenAlex | "Mekong Delta saltwater intrusion" | 5 | 5 | 0 |
| 262 | OpenAlex | "salinity forecasting Vietnam" | 13 | 13 | 0 |
| 263 | Crossref single work | 10.1029/2026gl122717 | | opened (title, abstract) | not relevant |
| 264 | Crossref single work | 10.1016/j.ssaho.2026.103918 | | opened (title only, no abstract) | borderline, see Section 3 |
| 265 | WebSearch (standard) | Mekong Delta salinity forecast November 2026 | 10 links | | 0 (only 2025-26 dry-season news; no research output) |
| 266 | WebSearch | dự báo xâm nhập mặn xác suất Đồng bằng sông Cửu Long | 10 links | | 0 (process models, KNN/ANN Ham Luong, regression for Vinh Long; no probabilistic forecast; all older) |
| 267 | WebSearch | conformal prediction salinity forecast uncertainty | 10 links | | 0 (no salinity application; Black Sea sea-level and data-assimilation conformal papers only) |
| 268 | WebSearch | "reconstructing incomplete daily river salinity records" Earth Science Informatics | 10 links | | 0 (again only 10.1007/s41748-026-01090-x, a different paper) |
| 269 | WebSearch | salinity forecast cost-loss OR economic value probabilistic Mekong Delta rice sowing 2026 | 10 links | | 0 (Tran and Le 2025 Water 17(9):1355 and the known cost-under-uncertainty paper only) |

Failed attempts (not counted above): first run of rows 230-235 with `from_created_date` returned HTTP 429 "plan upgrade required" for all 6; a first run of the Crossref rows crashed on a console encoding error (rerun fine).

## 2. Verdict per claim

- **(i) Multi-station salinity forecast verified against an operational national forecast: HOLDS** (search scope). Nothing found in rows 230-269.
- **(ii) Conformal intervals for salinity forecasts at stations or provinces left out of training: MUST BE NARROWED** (unchanged from 03/11; wording E1 of 02/11, citing the HCMUNRE Zenodo reconstruction and Pal et al. 2026). The HCMUNRE journal article is still not indexed (rows 251, 268) and the Zenodo record is unchanged since 20/10 (row 258). Nothing new in conformal salinity (rows 233, 239, 267).
- **(iii) Relative-economic-value comparison of probabilistic and official deterministic salinity forecasts: HOLDS** (rows 234, 269).
- **(iv) Cost/loss evaluation of a seasonal salinity forecast for a sowing decision: HOLDS** (rows 235, 252-256, 269). Apel 2020 and Tran 2025 have no new citers in the free OpenAlex window.
- **Introduction (ML salinity forecasts are point forecasts, mostly one or a few stations, one pooled 44, none tested at left-out stations): HOLDS.** No new Mekong ML salinity forecast found. Cong 18(19) and 18(10) have no citers (rows 252-253), RSASE none (row 254).

## 3. New relevant works

None that must be cited. For awareness only:
- 10.1016/j.ssaho.2026.103918 (Truong, Hang, Tam et al., Soc. Sci. Humanit. Open, created 2026-11-04): "When more information is not enough: AI-enabled advisory and coordinated farming decisions under uncertainty among smallholder farmers in the Mekong Delta". Record verified (Crossref), title only, abstract not read. Appears to be a farmer-survey advisory study; no sign of a salinity forecast or cost/loss test, but not opened beyond the title.
- 10.1029/2026gl122717 (Yin et al., GRL, 2026-11-05): intrusion seasonality under climate change in Pamlico estuary (USA). Process modelling, not forecasting; not relevant.

## 4. Competitor news

- CTU/IGES/UNU (Cong, Downes, Minh, Kumar, Ty): no new output since 02/11 (row 257); no citers of Water 18(19) or 18(10) (rows 252-253).
- HCMUNRE (Nguyen H.T.T., Tran H.M.T., Le G.S.): Earth Science Informatics article NOT published or indexed as of 8 Nov (rows 251, 268). Zenodo reconstruction record unchanged (row 258). No forecasting output seen. No author ID was available for the group in OpenAlex, so the author-based check (row 257) did not cover them; they were checked only by Crossref name search (row 246, 0 hits) and the title searches.
- RSASE group (Nguyen D.Q.H.): nothing new (rows 254, 257).
- Kantoush / Doan Van Binh / Apel: nothing new (rows 247-250). Authors were name-searched only through Crossref (weak), not by OpenAlex ID.
- New names: none.

## 5. What could not be checked

- OpenAlex `from_created_date` (premium): replaced by publication date; works indexed late with an earlier publication date are missed.
- Semantic Scholar, Google Scholar: not attempted today (429 on 02-03/11).
- Gerritsma (2026) TU Delft dissertation: not retried; abstract still unread.
- HCMUNRE, Kantoush, Doan, Apel, Downes: no OpenAlex author IDs used; name-based Crossref search only (weak).
- Full texts: Cong 18(19), ssaho.2026.103918 not read.
- Zenodo "Mekong salinity" query did not narrow (row 241); the newest-25 screening only covers 4-8 Nov and is dominated by non-Mekong records.
- OpenAlex screening: top 50 per query where totals exceeded 50 (rows 230 only: 161 total); titles only, no abstracts.
- Indexing lag of OpenAlex/Crossref is days to weeks: works of the last week may not yet appear. Rerun on the day before submission, including Springer (Earth Science Informatics) and Zenodo for the HCMUNRE group.
- Side note: the owner's own code release (Zenodo 10.5281/zenodo.23923297, created 3 Nov 2026) is publicly indexed in OpenAlex. Not a novelty issue, but it is a public record that matches the project name.
