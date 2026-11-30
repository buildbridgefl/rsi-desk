# Auto-trendline study (shares, simulated)

Run 2026-11-29 23:46 ET. TEST = 2026-05-31 to today; CHECK = everything before.
Avg = average % per trade after 2 bps/side. Edge = Avg minus benchmark (every bar, same side, same exit).

## SPY  (2024-01-02 to 2026-11-27)

| Swing K | Rule | Side | Window | Exit | Trades | Win % | Avg % | Benchmark % | Edge % | p |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | TOUCH | long | TEST | day | 33 | 36 | -0.118 | -0.110 | -0.008 | 0.553 |
| 3 | TOUCH | long | TEST | next | 33 | 36 | -0.332 | -0.140 | -0.192 | 0.858 |
| 3 | TOUCH | long | CHECK | day | 172 | 45 | -0.007 | -0.025 | +0.018 | 0.290 |
| 3 | TOUCH | long | CHECK | next | 172 | 56 | +0.058 | +0.059 | -0.000 | 0.507 |
| 3 | TOUCH | short | TEST | day | 30 | 50 | -0.038 | +0.030 | -0.068 | 0.824 |
| 3 | TOUCH | short | TEST | next | 30 | 40 | -0.206 | +0.060 | -0.267 | 0.920 |
| 3 | TOUCH | short | CHECK | day | 135 | 43 | -0.092 | -0.055 | -0.037 | 0.809 |
| 3 | TOUCH | short | CHECK | next | 135 | 41 | -0.209 | -0.139 | -0.071 | 0.788 |
| 3 | TOUCH+PA+V | long | TEST | day | 1 | 100 | +0.115 | -0.110 | +0.225 | 0.196 |
| 3 | TOUCH+PA+V | long | TEST | next | 1 | 100 | +0.136 | -0.140 | +0.277 | 0.346 |
| 3 | TOUCH+PA+V | long | CHECK | day | 8 | 38 | -0.144 | -0.025 | -0.119 | 0.789 |
| 3 | TOUCH+PA+V | long | CHECK | next | 8 | 62 | +0.085 | +0.059 | +0.026 | 0.470 |
| 3 | TOUCH+PA+V | short | TEST | day | 1 | 0 | -0.456 | +0.030 | -0.486 | 0.945 |
| 3 | TOUCH+PA+V | short | TEST | next | 1 | 0 | -1.143 | +0.060 | -1.204 | 0.907 |
| 3 | TOUCH+PA+V | short | CHECK | day | 7 | 29 | -0.351 | -0.055 | -0.297 | 0.965 |
| 3 | TOUCH+PA+V | short | CHECK | next | 7 | 14 | -0.584 | -0.139 | -0.445 | 0.887 |
| 5 | TOUCH | long | TEST | day | 17 | 24 | -0.141 | -0.110 | -0.031 | 0.641 |
| 5 | TOUCH | long | TEST | next | 17 | 35 | -0.157 | -0.140 | -0.017 | 0.540 |
| 5 | TOUCH | long | CHECK | day | 130 | 42 | -0.047 | -0.025 | -0.021 | 0.680 |
| 5 | TOUCH | long | CHECK | next | 130 | 54 | -0.082 | +0.059 | -0.141 | 0.940 |
| 5 | TOUCH | short | TEST | day | 26 | 50 | -0.006 | +0.030 | -0.037 | 0.682 |
| 5 | TOUCH | short | TEST | next | 26 | 50 | -0.035 | +0.060 | -0.095 | 0.667 |
| 5 | TOUCH | short | CHECK | day | 87 | 39 | -0.079 | -0.055 | -0.025 | 0.704 |
| 5 | TOUCH | short | CHECK | next | 87 | 39 | -0.216 | -0.139 | -0.077 | 0.748 |
| 5 | TOUCH+PA+V | long | TEST | day | 0 | | | | | |
| 5 | TOUCH+PA+V | long | TEST | next | 0 | | | | | |
| 5 | TOUCH+PA+V | long | CHECK | day | 7 | 29 | -0.202 | -0.025 | -0.177 | 0.868 |
| 5 | TOUCH+PA+V | long | CHECK | next | 7 | 57 | +0.032 | +0.059 | -0.026 | 0.532 |
| 5 | TOUCH+PA+V | short | TEST | day | 2 | 0 | -0.339 | +0.030 | -0.370 | 0.942 |
| 5 | TOUCH+PA+V | short | TEST | next | 2 | 0 | -1.341 | +0.060 | -1.401 | 0.967 |
| 5 | TOUCH+PA+V | short | CHECK | day | 4 | 50 | -0.196 | -0.055 | -0.141 | 0.779 |
| 5 | TOUCH+PA+V | short | CHECK | next | 4 | 25 | -0.421 | -0.139 | -0.283 | 0.738 |

## QQQ  (2024-01-02 to 2026-11-27)

| Swing K | Rule | Side | Window | Exit | Trades | Win % | Avg % | Benchmark % | Edge % | p |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | TOUCH | long | TEST | day | 18 | 22 | -0.153 | -0.125 | -0.028 | 0.583 |
| 3 | TOUCH | long | TEST | next | 18 | 28 | -0.599 | -0.223 | -0.376 | 0.826 |
| 3 | TOUCH | long | CHECK | day | 154 | 49 | -0.032 | -0.023 | -0.009 | 0.553 |
| 3 | TOUCH | long | CHECK | next | 154 | 59 | +0.090 | +0.087 | +0.003 | 0.485 |
| 3 | TOUCH | short | TEST | day | 29 | 62 | +0.104 | +0.045 | +0.060 | 0.283 |
| 3 | TOUCH | short | TEST | next | 28 | 68 | +0.587 | +0.143 | +0.445 | 0.086 |
| 3 | TOUCH | short | CHECK | day | 126 | 39 | -0.084 | -0.057 | -0.027 | 0.704 |
| 3 | TOUCH | short | CHECK | next | 126 | 46 | +0.003 | -0.167 | +0.170 | 0.072 |
| 3 | TOUCH+PA+V | long | TEST | day | 0 | | | | | |
| 3 | TOUCH+PA+V | long | TEST | next | 0 | | | | | |
| 3 | TOUCH+PA+V | long | CHECK | day | 7 | 29 | -0.562 | -0.023 | -0.539 | 0.987 |
| 3 | TOUCH+PA+V | long | CHECK | next | 7 | 14 | -0.721 | +0.087 | -0.808 | 0.946 |
| 3 | TOUCH+PA+V | short | TEST | day | 1 | 100 | +0.265 | +0.045 | +0.221 | 0.245 |
| 3 | TOUCH+PA+V | short | TEST | next | 1 | 100 | +2.444 | +0.143 | +2.301 | 0.051 |
| 3 | TOUCH+PA+V | short | CHECK | day | 6 | 33 | -0.224 | -0.057 | -0.167 | 0.801 |
| 3 | TOUCH+PA+V | short | CHECK | next | 6 | 33 | +0.164 | -0.167 | +0.331 | 0.266 |
| 5 | TOUCH | long | TEST | day | 11 | 36 | -0.209 | -0.125 | -0.085 | 0.693 |
| 5 | TOUCH | long | TEST | next | 11 | 9 | -1.045 | -0.223 | -0.823 | 0.937 |
| 5 | TOUCH | long | CHECK | day | 99 | 43 | -0.085 | -0.023 | -0.062 | 0.856 |
| 5 | TOUCH | long | CHECK | next | 99 | 56 | -0.028 | +0.087 | -0.115 | 0.806 |
| 5 | TOUCH | short | TEST | day | 18 | 56 | -0.057 | +0.045 | -0.102 | 0.771 |
| 5 | TOUCH | short | TEST | next | 18 | 39 | -0.150 | +0.143 | -0.292 | 0.770 |
| 5 | TOUCH | short | CHECK | day | 93 | 38 | -0.134 | -0.057 | -0.077 | 0.887 |
| 5 | TOUCH | short | CHECK | next | 93 | 42 | -0.296 | -0.167 | -0.129 | 0.822 |
| 5 | TOUCH+PA+V | long | TEST | day | 0 | | | | | |
| 5 | TOUCH+PA+V | long | TEST | next | 0 | | | | | |
| 5 | TOUCH+PA+V | long | CHECK | day | 8 | 25 | -0.342 | -0.023 | -0.319 | 0.936 |
| 5 | TOUCH+PA+V | long | CHECK | next | 8 | 50 | +0.070 | +0.087 | -0.017 | 0.525 |
| 5 | TOUCH+PA+V | short | TEST | day | 2 | 50 | +0.418 | +0.045 | +0.373 | 0.135 |
| 5 | TOUCH+PA+V | short | TEST | next | 2 | 0 | -2.256 | +0.143 | -2.399 | 0.971 |
| 5 | TOUCH+PA+V | short | CHECK | day | 5 | 40 | -0.282 | -0.057 | -0.224 | 0.856 |
| 5 | TOUCH+PA+V | short | CHECK | next | 5 | 40 | -0.198 | -0.167 | -0.031 | 0.506 |

## How to read this

- Compare TOUCH with TOUCH+PA+V on the same line: that is the test of whether price action + volume help.
- Under 30 trades means nothing. A good TEST with a bad CHECK is luck.
- 64 cells tested; ~3 will hit p < 0.05 by chance.
- Shares only. Options would add spread and decay on top.
