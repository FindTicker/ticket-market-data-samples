#!/usr/bin/env python3
"""Validate the sample CSVs against datapackage.json.

Checks every resource for: strict UTF-8 with no BOM, LF line endings, a header that
matches the schema field order, equal column counts, typed values, required fields,
patterns, enums, numeric bounds, primary keys, and foreign keys.

Usage:
    python scripts/validate_csvs.py

Exit code 0 means every check passed.
"""
import csv
import io
import json
import re
import sys
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

errors = []


def err(where, msg):
    errors.append(f"{where}: {msg}")


def read_text(path):
    raw = path.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        err(path.name, "starts with a UTF-8 BOM")
    if b"\r" in raw:
        err(path.name, "has CR characters (use LF line endings)")
    if b"\x00" in raw:
        err(path.name, "has NUL bytes")
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError as e:
        err(path.name, f"not valid UTF-8: {e}")
        return raw.decode("utf-8", "replace")


def parse(value, ftype):
    if ftype == "string":
        return value
    if ftype == "integer":
        if not re.fullmatch(r"-?\d+", value):
            raise ValueError("not an integer")
        return int(value)
    if ftype == "number":
        if not re.fullmatch(r"-?\d+(\.\d+)?", value):
            raise ValueError("not a plain decimal number")
        return float(value)
    if ftype == "date":
        return date.fromisoformat(value)
    if ftype == "datetime":
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", value):
            raise ValueError("not an ISO 8601 UTC datetime like 2026-12-14T00:00:00Z")
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    raise ValueError(f"unknown type {ftype}")


def check_resource(res, keys):
    path = ROOT / res["path"]
    name = res["path"]
    if not path.exists():
        err(name, "missing")
        return 0
    text = read_text(path)
    if not text.endswith("\n"):
        err(name, "does not end with a newline")
    fields = res["schema"]["fields"]
    names = [f["name"] for f in fields]
    rows = list(csv.reader(io.StringIO(text)))
    if not rows:
        err(name, "empty")
        return 0
    if rows[0] != names:
        err(name, f"header {rows[0]} does not match schema {names}")
        return 0
    pk = res["schema"].get("primaryKey")
    seen = set()
    values = {n: [] for n in names}
    for i, row in enumerate(rows[1:], start=2):
        if len(row) != len(names):
            err(name, f"line {i} has {len(row)} columns, expected {len(names)}")
            continue
        rec = dict(zip(names, row))
        for f in fields:
            v = rec[f["name"]]
            c = f.get("constraints", {})
            if v != v.strip():
                err(name, f"line {i} {f['name']} has surrounding whitespace")
            if v == "":
                if c.get("required"):
                    err(name, f"line {i} {f['name']} is required but empty")
                continue
            try:
                pv = parse(v, f["type"])
            except ValueError as e:
                err(name, f"line {i} {f['name']}={v!r}: {e}")
                continue
            if "pattern" in c and not re.fullmatch(c["pattern"], v):
                err(name, f"line {i} {f['name']}={v!r} fails pattern")
            if "enum" in c and v not in c["enum"]:
                err(name, f"line {i} {f['name']}={v!r} not in {c['enum']}")
            if "minimum" in c and pv < c["minimum"]:
                err(name, f"line {i} {f['name']}={v} below {c['minimum']}")
            if "maximum" in c and pv > c["maximum"]:
                err(name, f"line {i} {f['name']}={v} above {c['maximum']}")
            if f["type"] == "number" and f["name"].endswith("_usd") and pv < 0:
                err(name, f"line {i} {f['name']}={v} is a negative price")
            values[f["name"]].append(v)
        if pk:
            key = tuple(rec[k] for k in pk)
            if key in seen:
                err(name, f"line {i} duplicate key {key}")
            seen.add(key)
        if "ticker_url" in rec and "event_id" in rec:
            if rec["ticker_url"] != f"https://findticker.com/events/{rec['event_id']}":
                err(name, f"line {i} ticker_url does not match event_id")
    for fk in res["schema"].get("foreignKeys", []):
        ref = keys.get(fk["reference"]["resource"])
        if ref is not None:
            missing = set(values[fk["fields"]]) - ref
            if missing:
                err(name, f"{len(missing)} {fk['fields']} values not in {fk['reference']['resource']}")
    if res["name"] == "events":
        keys["events"] = set(values["event_id"])
    return len(rows) - 1


def main():
    pkg_path = ROOT / "datapackage.json"
    pkg = json.loads(read_text(pkg_path))
    keys = {}
    counts = {}
    # events first so foreign keys can resolve
    resources = sorted(pkg["resources"], key=lambda r: r["name"] != "events")
    for res in resources:
        counts[res["path"]] = check_resource(res, keys)
    on_disk = {str(p.relative_to(ROOT)) for p in (ROOT / "data").glob("*.csv")}
    for extra in sorted(on_disk - set(counts)):
        err(extra, "CSV on disk but not declared in datapackage.json")
    for path, n in counts.items():
        print(f"{path}: {n} rows")
    if errors:
        print(f"\nFAIL: {len(errors)} problem(s)")
        for e in errors[:200]:
            print(f"  {e}")
        sys.exit(1)
    print(f"\nPASS: {len(counts)} CSVs, {sum(counts.values())} rows clean")


if __name__ == "__main__":
    main()
