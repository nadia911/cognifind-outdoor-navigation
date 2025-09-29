#!/usr/bin/env python3
# scripts/validate_nodes.py
import sys
import csv
from collections import defaultdict

def check(path):
    rows = []
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for r in reader:
            rows.append(r)
    ids = set()
    coords = defaultdict(list)
    errors = []
    for i, r in enumerate(rows, start=1):
        try:
            nid = int(r['id'])
        except:
            errors.append(f"Row {i}: invalid id '{r.get('id')}'")
            continue
        if nid in ids:
            errors.append(f"Duplicate id: {nid}")
        ids.add(nid)
        try:
            lat = float(r['latitude'])
            lon = float(r['longitude'])
        except:
            errors.append(f"Row {i} (id {nid}): invalid lat/lon")
            continue
        if not (-90 <= lat <= 90):
            errors.append(f"Row {i} (id {nid}): latitude out of range: {lat}")
        if not (-180 <= lon <= 180):
            errors.append(f"Row {i} (id {nid}): longitude out of range: {lon}")
        coords[(round(lat,6), round(lon,6))].append(nid)
        # decimal precision check
        lat_dec = len(str(lat).split('.')[-1]) if '.' in str(lat) else 0
        lon_dec = len(str(lon).split('.')[-1]) if '.' in str(lon) else 0
        if lat_dec < 5 or lon_dec < 5:
            errors.append(f"Row {i} (id {nid}): low decimal precision (lat_dec={lat_dec}, lon_dec={lon_dec})")
    # duplicates
    for k,v in coords.items():
        if len(v) > 1:
            errors.append(f"Duplicate coordinates {k} for IDs {v}")
    return errors

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scripts/validate_nodes.py data/campus_nodes.csv")
        sys.exit(1)
    path = sys.argv[1]
    errs = check(path)
    if not errs:
        print("Validation passed — no errors found.")
    else:
        print("Validation errors:")
        for e in errs:
            print(" -", e)
