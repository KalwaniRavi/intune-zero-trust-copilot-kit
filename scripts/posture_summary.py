import csv
import sys
from collections import Counter
from pathlib import Path


def as_bool(value: str) -> bool:
    return value.strip().lower() == "true"


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python posture_summary.py <device-posture.csv>")
        return 1

    path = Path(sys.argv[1])
    if not path.exists():
        print(f"File not found: {path}")
        return 1

    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    if not rows:
        print("No device rows found.")
        return 1

    platforms = Counter(row["platform"] for row in rows)
    compliance = Counter(row["compliance_state"] for row in rows)
    risk = Counter(row["defender_risk"] for row in rows)

    stale = [row for row in rows if int(row["last_checkin_days"]) > 30]
    mismatched = [
        row
        for row in rows
        if row["compliance_state"] == "Compliant"
        and row["defender_risk"] in {"High", "Medium"}
    ]
    missing_controls = [
        row
        for row in rows
        if not as_bool(row["encryption"])
        or not as_bool(row["firewall"])
        or not as_bool(row["os_supported"])
    ]

    print("# Device Posture Summary")
    print()
    print(f"Total devices: {len(rows)}")
    print(f"Platforms: {dict(platforms)}")
    print(f"Compliance: {dict(compliance)}")
    print(f"Defender risk: {dict(risk)}")
    print()
    print("## Attention areas")
    print(f"- Stale devices (>30 days): {len(stale)}")
    print(f"- Compliant devices with medium/high risk: {len(mismatched)}")
    print(f"- Devices missing baseline controls: {len(missing_controls)}")

    if mismatched:
        print()
        print("## Compliance/risk mismatches")
        for row in mismatched:
            print(
                f"- {row['device_id']}: {row['platform']}, "
                f"risk={row['defender_risk']}, last_checkin_days={row['last_checkin_days']}"
            )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

