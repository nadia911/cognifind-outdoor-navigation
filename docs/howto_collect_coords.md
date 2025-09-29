# How to collect campus coordinates (quick steps)

## Method A — Quick single point (Google Maps on desktop)
1. Open Google Maps and zoom to your campus.
2. Right-click the exact spot (building entrance / gate / bus stop) → "What's here?"
3. A small card appears with `lat, lon`. Click it, copy the coordinates.
4. Paste into `data/campus_nodes.csv` as a new row (replace placeholder coords).

## Method B — Multiple points: Google My Maps (recommended for many markers)
1. Visit https://mymaps.google.com and create a new map.
2. Add a marker for each point (name it clearly — include "Entrance" in the name for doors).
3. When finished, click the three dots (map options) → Export to KML/KMZ → choose "Entire map".
4. Save the KML to `data/raw/` (e.g., `data/raw/iust_map.kml`).
5. Run the KML converter:
