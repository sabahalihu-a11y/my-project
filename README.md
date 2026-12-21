# my-project — University of Duhok (Malta Campus) Land Area Research

Evidence-based research on the land area of the University of Duhok main (Malta)
campus, Duhok, Kurdistan Region, Iraq — reconciling the claimed figures
2.33 km² (2020 parking study) and 311 ha (TU Dortmund dissertation) with an
independent GIS measurement.

## Deliverable (Badini Kurdish report)

- `report/UoD_Malta_Campus_Area_Report_BADINI.pdf` — print-ready PDF (17 pp.)
- `report/UoD_Malta_Campus_Area_Report_BADINI.html` — RTL web version (best on-screen reading)
- `report/UoD_Malta_Campus_Area_Report_BADINI.md` — Markdown source text

Key result: OSM Malta polygon (way 514544364) geodesic area
**3,499,182 m² = 349.92 ha = 3.499 km² = 1,399.7 Iraqi dunams**
(1 Iraqi dunam = 2,500 m²). The 2.33 km² and 311 ha passages were **not**
retrieved from the primary texts and are marked **NOT OFFICIALLY VERIFIED**
in the report; no official campus-area figure was found on UoD's
Facts & Figures page.

## Data & reproducibility

- `data/osm_university_of_dohuk_way514544364.geojson` — OSM polygon as retrieved
- `data/osm_utm38n_coords.csv` — lon/lat + UTM Zone 38N coordinates
- `data/osm_area_calculation.json` — geodesic & UTM area calculations
- `maps/` — campus polygon map (UTM), two-campus locator map, comparison chart
- `research/make_maps.py` — map/chart generation
- `report/build_report.py` — report generator (HTML/MD/PDF from one source)

Rebuild: `python3 -m venv .venv && .venv/bin/pip install pyproj shapely matplotlib reportlab arabic-reshaper python-bidi pillow pymupdf` (as needed), then run the two scripts above.
