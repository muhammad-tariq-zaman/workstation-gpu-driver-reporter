# workstation-gpu-driver-reporter

Compare installed GPU drivers against the latest known version per workstation from a CSV: OUTDATED, CURRENT, AHEAD or UNKNOWN, worst first.

Sample input is included (sample-gpus.csv).

## How to run

```sh
python3 main.py sample-gpus.csv
```

## Example output

```
GPU driver check: 6 workstations
WS-102 (NVIDIA GeForce GTX 1660): OUTDATED - driver 536.99 is older than latest 546.17
WS-104 (Intel UHD Graphics 620): OUTDATED - driver 31.0.101.2121 is older than latest 31.0.101.2151
WS-105 (NVIDIA GeForce RTX 4070): AHEAD - driver 546.33 is newer than latest known 546.17
WS-101 (NVIDIA GeForce RTX 3060): CURRENT - driver 546.17 matches latest
WS-103 (AMD Radeon RX 6600): CURRENT - driver 23.11.1 matches latest
WS-106 (AMD Radeon RX 580): UNKNOWN - no latest version recorded
2 outdated, 1 ahead, 2 current, 1 unknown.
```

Standard library only. Run the tests with `python3 -m unittest discover`.
