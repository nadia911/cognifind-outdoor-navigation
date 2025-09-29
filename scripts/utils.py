# scripts/utils.py
import math
import csv

R = 6371000  # Earth radius (meters)

def haversine(lat1, lon1, lat2, lon2):
    """Return distance in meters between two lat/lon in decimal degrees."""
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi/2)**2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda/2)**2
    c = 2 * math.asin(math.sqrt(a))
    return R * c

def load_nodes_csv(path):
    """Return list of nodes loaded from CSV. Expected header: id,name,type,latitude,longitude,is_entrance,..."""
    nodes = []
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for r in reader:
            nodes.append({
                'id': int(r['id']),
                'name': r.get('name',''),
                'type': r.get('type',''),
                'latitude': float(r['latitude']),
                'longitude': float(r['longitude']),
                'is_entrance': r.get('is_entrance','').upper() in ('TRUE','1','T','YES','Y')
            })
    return nodes

def write_edges_csv(path, edges):
    import csv
    with open(path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['id','source_id','target_id','distance_m','estimated_time_min'])
        writer.writeheader()
        for e in edges:
            writer.writerow(e)
