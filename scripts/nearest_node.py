#!/usr/bin/env python3
# scripts/nearest_node.py
import sys
from utils import load_nodes_csv, haversine

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python scripts/nearest_node.py <lat> <lon> [nodes_csv]")
        sys.exit(1)
    lat = float(sys.argv[1])
    lon = float(sys.argv[2])
    nodes_csv = sys.argv[3] if len(sys.argv) > 3 else "data/campus_nodes.csv"
    nodes = load_nodes_csv(nodes_csv)
    best = None
    best_d = float('inf')
    for n in nodes:
        d = haversine(lat, lon, n['latitude'], n['longitude'])
        if d < best_d:
            best_d = d
            best = n
    if best:
        print(f"Nearest node: id={best['id']} name={best['name']} distance_m={round(best_d,2)}")
    else:
        print("No nodes found in", nodes_csv)
