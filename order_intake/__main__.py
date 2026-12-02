"""Read one JSON batch and write its fulfilment result to standard output."""

import argparse
import json
import sys
from pathlib import Path

from order_intake.processor import process_batch


def main():
    parser = argparse.ArgumentParser(description="Validate an order batch")
    parser.add_argument("input", type=Path, help="JSON file containing an orders array")
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        parser.error(f"Cannot read batch: {error}")
    if not isinstance(payload, dict) or not isinstance(payload.get("orders"), list):
        parser.error("Batch must be an object containing an orders array")
    result = process_batch(payload["orders"])
    json.dump(result, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
