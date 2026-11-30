"""Read a paper slip from the exercise data in this directory."""
import argparse
import json
from pathlib import Path

REPAIRS = json.loads(Path(__file__).with_name("repairs.json").read_text())


def open_by_slip(workshop, slip, attempts):
    for _ in range(attempts):
        recent = [r for r in reversed(REPAIRS) if r["workshop"] == workshop][:60]
        for repair in recent:
            if repair["slip"] == slip:
                return repair["number"]
    return None


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slip")
    parser.add_argument("attempts", type=int, nargs="?", default=1)
    args = parser.parse_args()
    print(open_by_slip("Harbor", args.slip, args.attempts))
