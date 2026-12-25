# Architecture

- **Pipeline:** Python scripts merge source posts into one dataset, enrich
  each stay (coordinates, photos, booking deep links), and verify counts
  before building.
- **Front end:** one HTML file embedding the dataset, with an explore feed,
  filters/sorting and a Leaflet map using price-pill markers.
- **Honesty rules:** stays without a real photo or booking link are labelled
  as such — no placeholder pretending to be real.
