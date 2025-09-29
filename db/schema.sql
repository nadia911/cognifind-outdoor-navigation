-- db/schema.sql
CREATE EXTENSION IF NOT EXISTS postgis;

CREATE TABLE campus_nodes (
  id INTEGER PRIMARY KEY,
  name TEXT,
  type TEXT,
  latitude DOUBLE PRECISION,
  longitude DOUBLE PRECISION,
  is_entrance BOOLEAN,
  notes TEXT,
  image_url TEXT
);

ALTER TABLE campus_nodes ADD COLUMN geom GEOGRAPHY(POINT,4326);

-- After importing CSV, run:
-- UPDATE campus_nodes SET geom = ST_SetSRID(ST_MakePoint(longitude, latitude), 4326)::geography;

CREATE TABLE campus_edges (
  id SERIAL PRIMARY KEY,
  source_id INTEGER REFERENCES campus_nodes(id),
  target_id INTEGER REFERENCES campus_nodes(id),
  distance_m DOUBLE PRECISION,
  estimated_time_min DOUBLE PRECISION
);

CREATE INDEX idx_nodes_geom ON campus_nodes USING GIST(geom);
