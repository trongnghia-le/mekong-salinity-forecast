# D7 checks (scripts/run_d7_checks.py)

Self-check passed: model and official REV areas (estimates and CIs) reproduce bootstrap_ci.csv. Brier scores here are on the rows with an official forecast (paired), so they differ slightly from metrics.csv.

## (a) Dressed benchmarks, 4 g/L, pooled, C/L 0.1-0.9

| design | model | REV area model | official (deterministic) | dressed official (log) | dressed official (g/L) | dressed persistence | model minus dressed official | Brier model | Brier dressed official | Brier diff |
|---|---|---|---|---|---|---|---|---|---|---|
| forward | hgb | 0.557 [0.510, 0.603] | 0.428 [0.337, 0.507] | 0.517 [0.456, 0.574] | 0.532 [0.487, 0.574] | 0.523 [0.455, 0.586] | 0.039 [-0.012, 0.098] | 0.058 [0.045, 0.073] | 0.067 [0.053, 0.081] | -0.008 [-0.020, 0.003] |
| forward | qr | 0.516 [0.478, 0.554] | 0.428 [0.337, 0.507] | 0.517 [0.456, 0.574] | 0.532 [0.487, 0.574] | 0.523 [0.455, 0.586] | -0.001 [-0.058, 0.060] | 0.070 [0.058, 0.083] | 0.067 [0.053, 0.081] | 0.003 [-0.010, 0.016] |
| loso | hgb | 0.552 [0.506, 0.597] | 0.428 [0.337, 0.507] | 0.517 [0.456, 0.574] | 0.532 [0.487, 0.574] | 0.523 [0.455, 0.586] | 0.035 [-0.018, 0.095] | 0.059 [0.046, 0.074] | 0.067 [0.053, 0.081] | -0.007 [-0.019, 0.004] |
| loso | qr | 0.511 [0.473, 0.549] | 0.428 [0.337, 0.507] | 0.517 [0.456, 0.574] | 0.532 [0.487, 0.574] | 0.523 [0.455, 0.586] | -0.006 [-0.065, 0.056] | 0.071 [0.059, 0.085] | 0.067 [0.053, 0.081] | 0.004 [-0.009, 0.018] |
| lopo | hgb | 0.550 [0.503, 0.595] | 0.428 [0.337, 0.507] | 0.517 [0.456, 0.574] | 0.532 [0.487, 0.574] | 0.523 [0.455, 0.586] | 0.033 [-0.017, 0.090] | 0.059 [0.046, 0.074] | 0.067 [0.053, 0.081] | -0.007 [-0.018, 0.003] |
| lopo | qr | 0.506 [0.469, 0.544] | 0.428 [0.337, 0.507] | 0.517 [0.456, 0.574] | 0.532 [0.487, 0.574] | 0.523 [0.455, 0.586] | -0.011 [-0.068, 0.050] | 0.075 [0.062, 0.088] | 0.067 [0.053, 0.081] | 0.008 [-0.005, 0.021] |

Per season (forward, hgb): model minus dressed official REV area

- 2024: 0.010 [-0.042, 0.095]
- 2025: 0.028 [-0.029, 0.087]
- 2026: 0.065 [-0.041, 0.216]
- pooled: 0.039 [-0.012, 0.098]

Dressing pool sizes (rows of earlier seasons): 2024 doff 363, 2024 doff_gl 363, 2024 dper 491, 2025 doff 531, 2025 doff_gl 531, 2025 dper 659, 2026 doff 879, 2026 doff_gl 879, 2026 dper 1007

## (b) Coverage of the CQR 90% interval by stratum

| design | model | stratum | level | n | value |
|---|---|---|---|---|---|
| forward | hgb | month | 1 | 53 | 1.000 |
| forward | hgb | month | 2 | 80 | 0.887 |
| forward | hgb | month | 3 | 218 | 0.936 |
| forward | hgb | month | 4 | 246 | 0.935 |
| forward | hgb | month | 5 | 135 | 0.874 |
| forward | hgb | dist_group | 0-15 | 276 | 0.913 |
| forward | hgb | dist_group | 15-40 | 243 | 0.914 |
| forward | hgb | dist_group | >40 | 159 | 0.956 |
| forward | hgb | dist_group | inland | 54 | 0.926 |
| forward | hgb | test_season | 2024 | 168 | 0.940 |
| forward | hgb | test_season | 2025 | 348 | 0.943 |
| forward | hgb | test_season | 2026 | 216 | 0.880 |
| forward | hgb | station | min | 732 | 0.778 |
| forward | hgb | station | median | 732 | 0.926 |
| forward | hgb | station | max | 732 | 1.000 |
| forward | hgb | station | n_below_0.80 | 28 | 3.000 |
| forward | hgb | station | n_below_0.70 | 28 | 0.000 |
| forward | hgb | serial | miss_rate_all_pairs | 649 | 0.085 |
| forward | hgb | serial | miss_rate_after_miss | 41 | 0.220 |
| forward | hgb | serial | miss_rate_after_hit | 608 | 0.076 |
| forward | qr | month | 1 | 53 | 1.000 |
| forward | qr | month | 2 | 80 | 0.975 |
| forward | qr | month | 3 | 218 | 0.936 |
| forward | qr | month | 4 | 246 | 0.955 |
| forward | qr | month | 5 | 135 | 0.956 |
| forward | qr | dist_group | 0-15 | 276 | 0.938 |
| forward | qr | dist_group | 15-40 | 243 | 0.951 |
| forward | qr | dist_group | >40 | 159 | 0.981 |
| forward | qr | dist_group | inland | 54 | 0.981 |
| forward | qr | test_season | 2024 | 168 | 1.000 |
| forward | qr | test_season | 2025 | 348 | 0.986 |
| forward | qr | test_season | 2026 | 216 | 0.870 |
| forward | qr | station | min | 732 | 0.815 |
| forward | qr | station | median | 732 | 0.981 |
| forward | qr | station | max | 732 | 1.000 |
| forward | qr | station | n_below_0.80 | 28 | 0.000 |
| forward | qr | station | n_below_0.70 | 28 | 0.000 |
| forward | qr | serial | miss_rate_all_pairs | 649 | 0.049 |
| forward | qr | serial | miss_rate_after_miss | 28 | 0.393 |
| forward | qr | serial | miss_rate_after_hit | 621 | 0.034 |
| loso | hgb | month | 1 | 53 | 0.962 |
| loso | hgb | month | 2 | 80 | 0.900 |
| loso | hgb | month | 3 | 218 | 0.922 |
| loso | hgb | month | 4 | 246 | 0.923 |
| loso | hgb | month | 5 | 135 | 0.859 |
| loso | hgb | dist_group | 0-15 | 276 | 0.870 |
| loso | hgb | dist_group | 15-40 | 243 | 0.918 |
| loso | hgb | dist_group | >40 | 197 | 0.959 |
| loso | hgb | dist_group | inland | 16 | 0.938 |
| loso | hgb | test_season | 2024 | 168 | 0.929 |
| loso | hgb | test_season | 2025 | 348 | 0.920 |
| loso | hgb | test_season | 2026 | 216 | 0.884 |
| loso | hgb | station | min | 732 | 0.556 |
| loso | hgb | station | median | 732 | 0.961 |
| loso | hgb | station | max | 732 | 1.000 |
| loso | hgb | station | n_below_0.80 | 28 | 3.000 |
| loso | hgb | station | n_below_0.70 | 28 | 1.000 |
| loso | hgb | serial | miss_rate_all_pairs | 649 | 0.096 |
| loso | hgb | serial | miss_rate_after_miss | 49 | 0.347 |
| loso | hgb | serial | miss_rate_after_hit | 600 | 0.075 |
| loso | qr | month | 1 | 53 | 0.981 |
| loso | qr | month | 2 | 80 | 0.988 |
| loso | qr | month | 3 | 218 | 0.927 |
| loso | qr | month | 4 | 246 | 0.939 |
| loso | qr | month | 5 | 135 | 0.941 |
| loso | qr | dist_group | 0-15 | 276 | 0.917 |
| loso | qr | dist_group | 15-40 | 243 | 0.942 |
| loso | qr | dist_group | >40 | 197 | 0.980 |
| loso | qr | dist_group | inland | 16 | 1.000 |
| loso | qr | test_season | 2024 | 168 | 1.000 |
| loso | qr | test_season | 2025 | 348 | 0.977 |
| loso | qr | test_season | 2026 | 216 | 0.847 |
| loso | qr | station | min | 732 | 0.741 |
| loso | qr | station | median | 732 | 0.963 |
| loso | qr | station | max | 732 | 1.000 |
| loso | qr | station | n_below_0.80 | 28 | 1.000 |
| loso | qr | station | n_below_0.70 | 28 | 0.000 |
| loso | qr | serial | miss_rate_all_pairs | 649 | 0.060 |
| loso | qr | serial | miss_rate_after_miss | 35 | 0.343 |
| loso | qr | serial | miss_rate_after_hit | 614 | 0.044 |
| lopo | hgb | month | 1 | 53 | 0.962 |
| lopo | hgb | month | 2 | 80 | 0.900 |
| lopo | hgb | month | 3 | 218 | 0.894 |
| lopo | hgb | month | 4 | 246 | 0.886 |
| lopo | hgb | month | 5 | 135 | 0.867 |
| lopo | hgb | dist_group | 0-15 | 276 | 0.866 |
| lopo | hgb | dist_group | 15-40 | 243 | 0.909 |
| lopo | hgb | dist_group | >40 | 213 | 0.906 |
| lopo | hgb | test_season | 2024 | 168 | 0.929 |
| lopo | hgb | test_season | 2025 | 348 | 0.908 |
| lopo | hgb | test_season | 2026 | 216 | 0.838 |
| lopo | hgb | station | min | 732 | 0.556 |
| lopo | hgb | station | median | 732 | 0.925 |
| lopo | hgb | station | max | 732 | 1.000 |
| lopo | hgb | station | n_below_0.80 | 28 | 6.000 |
| lopo | hgb | station | n_below_0.70 | 28 | 2.000 |
| lopo | hgb | serial | miss_rate_all_pairs | 649 | 0.114 |
| lopo | hgb | serial | miss_rate_after_miss | 63 | 0.397 |
| lopo | hgb | serial | miss_rate_after_hit | 586 | 0.084 |
| lopo | qr | month | 1 | 53 | 0.981 |
| lopo | qr | month | 2 | 80 | 0.963 |
| lopo | qr | month | 3 | 218 | 0.927 |
| lopo | qr | month | 4 | 246 | 0.935 |
| lopo | qr | month | 5 | 135 | 0.904 |
| lopo | qr | dist_group | 0-15 | 276 | 0.913 |
| lopo | qr | dist_group | 15-40 | 243 | 0.926 |
| lopo | qr | dist_group | >40 | 213 | 0.967 |
| lopo | qr | test_season | 2024 | 168 | 1.000 |
| lopo | qr | test_season | 2025 | 348 | 0.966 |
| lopo | qr | test_season | 2026 | 216 | 0.829 |
| lopo | qr | station | min | 732 | 0.741 |
| lopo | qr | station | median | 732 | 0.963 |
| lopo | qr | station | max | 732 | 1.000 |
| lopo | qr | station | n_below_0.80 | 28 | 1.000 |
| lopo | qr | station | n_below_0.70 | 28 | 0.000 |
| lopo | qr | serial | miss_rate_all_pairs | 649 | 0.072 |
| lopo | qr | serial | miss_rate_after_miss | 40 | 0.275 |
| lopo | qr | serial | miss_rate_after_hit | 609 | 0.059 |
