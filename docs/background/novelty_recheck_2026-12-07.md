# Novelty re-check of 7 December 2026 (window since 2026-11-01 / 2026-11-07)

Continues docs/background/novelty_recheck_2026-11-08.md (rows up to 269). All searches ran on 2026-12-07. Every statement is a search-scope statement, not a fact about the literature. No manuscript or repository file was edited except this one. User-Agent `mekong-salinity-novelty-check/1.0`, no email in any request, at least 1.3 s between requests. Raw responses: scratchpad `novelty1207/raw/` (session scratchpad, not in the repo).

Method notes. OpenAlex rows use `from_publication_date:2026-11-01` (from_created_date is premium) with relevance order, top 50 per query, titles screened (abstract only where noted). The OpenAlex window therefore also re-shows works from 1-7 Nov that the 8 Nov check already covered.

## 1. Query log (continuing from row 270)

| # | Engine | Query / filter | Total | Screened | Relevant |
|---|---|---|---|---|---|
| 270 | OpenAlex works, from_publication_date 2026-11-01 | "salinity forecast" | 1435 | top 50 | 1 borderline: Sai Gon-Dong Nai forecasting paper (Section 3); the rest soil, ocean, groundwater, oil. Owner's own Zenodo code release also appears |
| 271 | OpenAlex | "salinity prediction Mekong" | 53 | 50 | 0 (rice yield RSC Adv., groundwater, farm income, hydrogeochemistry) |
| 272 | OpenAlex | "salt intrusion forecast" | 160 | 50 | 0 (Gerritsma et al. ECSS k-epsilon model of a delta; GRL Pamlico; process models) |
| 273 | OpenAlex | "conformal prediction salinity" | 337 | 50 | 0 (all off-topic) |
| 274 | OpenAlex | "salinity economic value" | 4118 | 50 | 0 |
| 275 | OpenAlex | "seasonal forecast sowing salinity" | 55 | 50 | 0 |
| 276 | OpenAlex | "Mekong Delta salinity" | 132 | 50 | 0 new forecasting; J. Hydrol. Reg. Stud. MIKE 11 scenarios (10.1016/j.ejrh.2026.104029, created Oct) and RSC Adv. CNN-LSTM rice-yield (below) are not forecasts |
| 277 | OpenAlex | "saltwater intrusion Vietnam forecasting" | 14 | 14 | 1 borderline: same Sai Gon-Dong Nai paper |
| 278-282 | OpenAlex cites:<id> + from 2026-11-01 (Cong 18(19) W7214191557; Cong 18(10) W7161829978; RSASE W7214602809; Apel 2020 W2982230088; Tran 2025 W4407121263) | | 1; 1; 0; 0; 0 | all | Cong 18(10): one citer, a Springer CCIS chapter (Section 3). Cong 18(19): one citer, an English Broads field-observation preprint, off-topic |
| 283 | Crossref, from-pub-date 2026-11-01 | "salinity forecast" | 995 | top 50 | 0 |
| 284 | Crossref | "salinity Mekong" | 747 | top 50 | 0 (policy, fisheries, groundwater, sentiment) |
| 285 | Crossref | "salt intrusion prediction" | 14262 | top 50 | 0 |
| 286 | Crossref | "conformal salinity" | 1055 | top 50 | 0 (generic conformal papers, none about salinity) |
| 287 | Crossref | title of HCMUNRE reconstruction article (all dates) | | top 5 | 0: still not indexed. Top hits are the 2025 Discover AI paper and its Research Square preprint |
| 288 | Zenodo, mostrecent, created from 2026-11-07 | "salinity" | 697 | newest 25 | 0 (all plant stress, oil recovery, groundwater) |
| 289 | Zenodo | "Mekong salinity forecast" | 1758 | newest 25 | 0 (query did not narrow; unrelated forecasting records) |
| 290 | Zenodo single record | 23497554 (HCMUNRE reconstruction) | | opened | unchanged: created and updated 2026-10-20 |
| 291-298 | Crossref + OpenAlex single records | 10.1007/s41748-026-01380-4; 10.1007/978-981-92-7408-6_29; 10.1016/j.ejrh.2026.104029; 10.1039/d6ra05848e | | opened | first two have title and journal only, no abstract in either source; last two have abstracts |
| 299 | WebSearch | exact title of the Sai Gon-Dong Nai forecasting paper | 10 | | not found by title; only the related reconstruction paper 10.1007/s41748-026-01090-x (Nha Be imputation, not forecasting) |
| 300 | WebSearch | "Fortnightly Lookback" ... estuarine salinity | 10 | | not found (only HESS 2025 and Mekong tidal papers, older) |
| 301 | WebSearch | HCMUNRE reconstruction title | 10 | | not found; same 10.1007/s41748-026-01090-x only |

Failed attempts: none by HTTP. A first screen printed through a cp1252 console and crashed on non-ASCII titles; raw files were intact and re-parsed as UTF-8. Author-ID searches were not run (no IDs; not asked).

## 2. Verdict per claim

- **(i) Multi-station salinity forecast verified against an operational national forecast: HOLDS** (search scope). Nothing in rows 270-301.
- **(ii) Conformal intervals for salinity forecasts at stations or provinces left out of training: MUST BE NARROWED** (unchanged from 03/11 and 08/11: keep wording E1, citing the HCMUNRE Zenodo reconstruction and Pal et al. 2026). The HCMUNRE journal article is still not indexed (rows 287, 301) and the Zenodo record is unchanged (row 290). No new conformal salinity work (rows 273, 286).
- **(iii) Relative-economic-value comparison of probabilistic and official deterministic salinity forecasts: HOLDS** (rows 274, 276).
- **(iv) Cost/loss evaluation of a seasonal salinity forecast for a sowing decision: HOLDS** (rows 275, 278-282). Apel 2020 and Tran 2025 have no new citers.
- **Introduction (ML salinity forecasts in the delta are point forecasts, mostly one or a few stations, one pooled 44, none tested at left-out stations): HOLDS for the Mekong Delta.** The one new forecasting paper concerns the Sai Gon-Dong Nai system (not the Mekong, see Section 3); its abstract was not read, so whether it tests unseen stations is unknown. If the intro says "in Vietnam" rather than "in the Mekong Delta", read that paper first.

## 3. New relevant works (DOI verified by opening the Crossref and OpenAlex records)

- 10.1007/s41748-026-01380-4 (Earth Systems and Environment, 2026-12-04; first author Nguyen Thi Diem Thuy, Hiroshi among later authors): "Multivariate Multistep Deep Learning Framework for Forecasting Salinity and Water Levels in the Sai Gon-Dong Nai River System, Vietnam". Multi-step deep-learning salinity forecast, a different river system (Ho Chi Minh City / Dong Nai), title only, no abstract available in either index or by web search. Not Mekong, so claims (i)-(iv) are untouched; cite as an awareness item for "ML point forecasts" only after the abstract is read. Probable family of 10.1007/s41748-026-01090-x (Nha Be imputation).
- 10.1007/978-981-92-7408-6_29 (Springer CCIS, 2026-11-13; Khang Nguyen Duy, Luong Thanh Tra Ngo, Khuong Nguyen-An): "What Makes a Fortnightly Lookback Work? Spectral Triangulation of Tidal Structure in Daily Estuarine Salinity". It cites Cong 18(10) (OpenAlex). Title suggests a daily estuarine salinity forecasting-input study (lookback window and tidal structure), region and method unread. Possibly relevant to the tide-feature argument; open the chapter before submission.
- 10.1039/d6ra05848e (RSC Advances, 2026-12-03): CNN-LSTM drought-salinity stress vs rice yield, Mekong Delta, remote sensing. Abstract read: yield and stress mapping, not a salinity forecast, no cost/loss. Not relevant to the claims.
- 10.1016/j.ejrh.2026.104029 (J. Hydrol. Reg. Stud. 2026-12, created 12 Oct): MIKE 11 scenarios of salinity intrusion under upstream development and sea-level rise. Abstract read: scenario modelling, not an operational forecast. Not relevant to the claims.
- Seen and dismissed: 10.1038/s41598-026-80595-x (Yangtze Estuary, ML identification of salinity anomalies, not Mekong, not read beyond title); 10.1016/j.ecss.2026.110411 (Gerritsma et al., k-epsilon salt dynamics in a delta, process model).

Nothing found that must be cited.

## 4. Competitor news

- CTU/IGES/UNU (Cong, Downes, Minh, Kumar, Ty): no new output found by search; Cong 18(10) has one new citer (Springer chapter above), Cong 18(19) none relevant.
- HCMUNRE (Nguyen H.T.T., Tran H.M.T., Le G.S.): Earth Science Informatics reconstruction article still NOT indexed in Crossref or OpenAlex as of 7 Dec (rows 287, 301); Zenodo record unchanged since 20/10. No forecasting output seen.
- RSASE group (Nguyen D.Q.H.): no new output; RSASE paper has no citers (row 280).
- Kantoush / Doan Van Binh / Apel: no new output surfaced in any topical query (no author-ID search run).
- New names: Khang Nguyen Duy, Luong Thanh Tra Ngo, Khuong Nguyen-An (CCIS chapter); Nguyen Thi Diem Thuy et al. (Sai Gon-Dong Nai). Neither is known as a Mekong competitor.

## 5. What could not be checked

- Abstracts of the two Springer items in Section 3 (not in Crossref or OpenAlex; WebSearch did not surface them). Open them on springer.com before submission.
- No OpenAlex author-ID searches today (not requested); competitor coverage is topical only.
- OpenAlex rows are relevance-ordered top 50 on titles; "salinity forecast" (1435) and "salinity economic value" (4118) are far larger than screened. Zenodo "Mekong" term does not narrow (row 289).
- Indexing lag of days to weeks; the last week may be missing. Semantic Scholar and Google Scholar not tried.
- Rerun on the day before submission, including Springer (Earth Science Informatics, Earth Systems and Environment).
