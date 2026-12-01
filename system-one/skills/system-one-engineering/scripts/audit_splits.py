#!/usr/bin/env python3
"""Audit a custody-only JSONL split manifest. No labels or raw states required."""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

FIELDS = ("id", "partition", "source_id", "source_family", "state_sha256")
OVERLAP_KEYS = ("source_id", "source_family", "state_sha256")
SHA256 = re.compile(r"[0-9a-f]{64}")


def distinct_keys(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def audit(lines):
    seen = {key: {} for key in ("id", *OVERLAP_KEYS)}
    partitions = Counter()
    malformed, collisions = [], []
    for number, line in enumerate(lines, 1):
        if not line.strip():
            malformed.append({"line": number, "check": "blank_line"})
            continue
        try:
            row = json.loads(line, object_pairs_hook=distinct_keys)
        except (ValueError, RecursionError):
            malformed.append({"line": number, "check": "invalid_or_duplicate_json_key"})
            continue
        if not isinstance(row, dict) or set(row) != set(FIELDS):
            malformed.append({"line": number, "check": "wrong_fields"})
            continue
        if any(not isinstance(row[k], str) or not row[k] or row[k].strip() != row[k]
               for k in FIELDS) or not SHA256.fullmatch(row["state_sha256"]):
            malformed.append({"line": number, "check": "invalid_or_missing_identity"})
            continue
        partition = row["partition"]
        partitions[partition] += 1
        for key in seen:
            prior = seen[key].setdefault(row[key], (number, partition))
            if prior[0] != number and (key == "id" or prior[1] != partition):
                collisions.append({
                    "check": "duplicate_id" if key == "id" else "cross_partition_" + key,
                    "lines": [prior[0], number],
                })
    status = ("invalid_manifest" if malformed or len(partitions) < 2 else
              "overlap" if collisions else "no_exact_overlap")
    result = {"status": status, "partitions": dict(sorted(partitions.items())),
              "malformed": malformed, "collisions": collisions}
    if len(partitions) < 2:
        result["reason"] = "fewer_than_two_partitions"
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, help="private JSONL manifest")
    args = parser.parse_args()
    try:
        with args.manifest.open(encoding="utf-8-sig") as stream:
            result = audit(stream)
    except (OSError, UnicodeError):
        print(json.dumps({"status": "input_unreadable"}))
        return 2
    print(json.dumps(result, indent=2))
    return {"no_exact_overlap": 0, "overlap": 1, "invalid_manifest": 2}[result["status"]]


if __name__ == "__main__":
    sys.exit(main())
