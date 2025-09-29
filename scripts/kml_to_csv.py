#!/usr/bin/env python3
# scripts/kml_to_csv.py
import sys
import csv
import xml.etree.ElementTree as ET
from pathlib import Path

KML_NS = {'kml': 'http://www.opengis.net/kml/2.2'}

def parse_kml(kml_path):
    tree = ET.parse(kml_path)
    root = tree.getroot()
    placemarks = root.findall('.//kml:Placemark', KML_NS)
    results = []
    for pm in placemarks:
        name_el = pm.find('kml:name', KML_NS)
        name = name_el.text.strip() if name_el is not None else ''
        # try Point coordinates first
        coord_el = pm.find('.//kml:Point/kml:coordinates', KML_NS)
        if coord_el is None:
            # fallback: maybe LineString or other geometry, skip for nodes
            continue
        coords_text = coord_el.text.strip()
        # KML coords format: lon,lat[,alt]
        lon_str, lat_str, *_ = coords_text.split(',')
        try:
            lat = float(lat_str)
            lon = float(lon_str)
        except:
            continue
        results.append({'name': name, 'latitude': lat, 'longitude': lon})
    return results

def write_csv(records, out_csv):
    fieldnames = ['id','name','type','latitude','longitude','is_entrance','notes','image_url']
    with open(out_csv, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for i, r in enumerate(records, start=1):
            writer.writerow({
                'id': i,
                'name': r['name'],
                'type': 'landmark',
                'latitude': r['latitude'],
                'longitude': r['longitude'],
                'is_entrance': 'FALSE',
                'notes': '',
                'image_url': ''
            })

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python scripts/kml_to_csv.py path/input.kml path/output.csv")
        sys.exit(1)
    inp = Path(sys.argv[1])
    out = Path(sys.argv[2])
    if not inp.exists():
        print("Input KML not found:", inp)
        sys.exit(1)
    recs = parse_kml(str(inp))
    if not recs:
        print("No placemarks/points found in KML.")
    write_csv(recs, str(out))
    print(f"Wrote {len(recs)} nodes to {out}")
