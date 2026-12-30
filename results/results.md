SYNTHETIC data. 20 template splits, about 144 test messages each. Error = share of proposed actions that are wrong, at a given share of actions kept.

| method | AURC (lower is better) | error at 50% | error at 70% | error at 90% | splits beating confidence |
|---|---|---|---|---|---|
| single pass | 0.449 ± 0.064 | 0.449 ± 0.064 | 0.449 ± 0.064 | 0.449 ± 0.064 | 0/20 |
| self-reported confidence | 0.328 ± 0.054 | 0.326 ± 0.083 | 0.379 ± 0.068 | 0.425 ± 0.059 | 0/20 |
| consistency gate | 0.377 ± 0.072 | 0.359 ± 0.078 | 0.383 ± 0.069 | 0.419 ± 0.064 | 2/20 |
| gate x confidence | 0.325 ± 0.056 | 0.320 ± 0.079 | 0.372 ± 0.065 | 0.418 ± 0.066 | 13/20 |
| ablation: word variants only | 0.405 ± 0.069 | 0.400 ± 0.070 | 0.400 ± 0.070 | 0.421 ± 0.064 | 1/20 |
| ablation: letter variants only | 0.399 ± 0.073 | 0.390 ± 0.078 | 0.396 ± 0.073 | 0.425 ± 0.065 | 2/20 |
| ablation: 3 variants | 0.397 ± 0.070 | 0.388 ± 0.073 | 0.393 ± 0.071 | 0.424 ± 0.064 | 1/20 |
