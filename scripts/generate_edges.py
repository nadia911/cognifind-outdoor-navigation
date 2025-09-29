#!/usr/bin/env python3
# scripts/generate_edges.py
import csv
import argparse
from itertools import combinations
from utils import haversine, load_nodes_csv, write_edges_csv

WALK_SPEED_MPS = 1.4  # meters per second ~ approx. 5 km/h

def main(nodes_csv, edges_csv, max_dist):
    nodes = load_nodes_csv(nodes_csv)
    edges = []
    eid = 1
    for a,b in combinations(nodes,2):
        d = haversine(a['latitude'], a['longitude'], b['latitude'], b['longitude'])
        if d <= max_dist:
            estimated_min = round((d / WALK_SPEED_MPS) / 60.0, 2)
            edges.append({
                'id': eid,
                'source_id': a['id'],
                'target_id': b['id'],
                'distance_m': round(d, 2),
                'estimated_time_min': estimated_min
            })
            # add reverse direction (undirected graph as two directed edges)
            eid += 1
            edges.append({
                'id': eid,
                'source_id': b['id'],
                'target_id': a['id'],
                'distance_m': round(d, 2),
                'estimated_time_min': estimated_min
            })
            eid += 1
    write_edges_csv(edges_csv, edges)
    print(f"Wrote {len(edges)} edges to {edges_csv}")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--nodes", default="data/campus_nodes.csv")
    p.add_argument("--edges", default="data/campus_edges.csv")
    p.add_argument("--max-distance", type=float, default=400.0)
    args = p.parse_args()
    main(args.nodes, args.edges, args.max_distance)
