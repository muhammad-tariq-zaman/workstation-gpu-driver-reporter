"""Compare installed GPU drivers against the latest known version,
from a CSV.

Usage: python3 main.py sample-gpus.csv
The CSV holds: workstation, gpu_model, driver_version,
latest_driver_version. Versions are compared as dotted numbers, so
546.17 is older than 546.33 and 23.11.1 is newer than 23.5.2. A driver
is OUTDATED when older than the latest known version, CURRENT when it
matches, AHEAD when it is newer than the latest known version, and
UNKNOWN when no latest version is recorded. Outdated drivers come
first, then ahead, current and unknown.
"""
import argparse
import csv


def parse_version(value):
    return tuple(int(part) for part in value.strip().split("."))


def compare_versions(installed, latest):
    a = parse_version(installed)
    b = parse_version(latest)
    length = max(len(a), len(b))
    a = a + (0,) * (length - len(a))
    b = b + (0,) * (length - len(b))
    if a < b:
        return -1
    if a > b:
        return 1
    return 0


def load_gpus(path):
    gpus = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            gpus.append({
                "workstation": row["workstation"].strip(),
                "gpu": row["gpu_model"].strip(),
                "driver": row["driver_version"].strip(),
                "latest": (row.get("latest_driver_version") or "").strip(),
            })
    return gpus


def verdict(gpu):
    if not gpu["latest"]:
        return ("UNKNOWN", "no latest version recorded")
    compared = compare_versions(gpu["driver"], gpu["latest"])
    if compared < 0:
        return ("OUTDATED", f"driver {gpu['driver']} is older than latest "
                            f"{gpu['latest']}")
    if compared > 0:
        return ("AHEAD", f"driver {gpu['driver']} is newer than latest "
                         f"known {gpu['latest']}")
    return ("CURRENT", f"driver {gpu['driver']} matches latest")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", help="GPU drivers CSV file")
    args = parser.parse_args(argv)
    gpus = load_gpus(args.path)
    results = [(g, *verdict(g)) for g in gpus]
    order = {"OUTDATED": 0, "AHEAD": 1, "CURRENT": 2, "UNKNOWN": 3}
    results.sort(key=lambda r: (order[r[1]], r[0]["workstation"]))
    print(f"GPU driver check: {len(results)} workstations")
    for gpu, label, detail in results:
        print(f"{gpu['workstation']} ({gpu['gpu']}): {label} - {detail}")
    counts = {v: sum(1 for _, label, _ in results if label == v)
              for v in ("OUTDATED", "AHEAD", "CURRENT", "UNKNOWN")}
    print(f"{counts['OUTDATED']} outdated, {counts['AHEAD']} ahead, "
          f"{counts['CURRENT']} current, {counts['UNKNOWN']} unknown.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
