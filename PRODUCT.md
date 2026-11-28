# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

Static HTML/CSS/JS, no build step (`index.html` + `data/donnees.js`, opens by double-click). MapLibre GL JS for rendering; IGN Géoplateforme for basemaps (Plan IGN, aerial photography, hillshade). Choice proposed by Claude and validated by the user.

## Users

- **Portfolio reviewers**: jury members, recruiters and teachers looking at a GIS student or professional's work. They judge the quality of the rendering and the soundness of the method (CRS correction, joins, sources).
- **River managers**: river syndicates, consulting firms and local authorities. They need to read the network state quickly at a given hour, compare sensors and basins, and read exact values.

## Product Purpose

An interactive web map showing temperature along 22 river reaches in the Roya, Bévéra and Menton coastal basins (Alpes-Maritimes), driven by 18 sensors with hourly readings over 55 hours (2025-01-01 06:00 → 2025-01-03 12:00). A time cursor plays the series back and the river symbology changes with temperature.
Success means a reader understands, without explanation: (1) where and when the water gets close to freezing (below 1 °C), (2) the contrasts between basins and between upstream and downstream, (3) how temperatures evolve over the 55 hours (day/night cycle, trend).

## Positioning

Each reach in the BD TOPO hydrography is tied to its own sensor, and its own BD TOPO topographic catchment. The map shows the time series on the real network geometry, not as interpolated points.

## Operating Context

Data was prepared in QGIS. The river layer was declared EPSG:4326 but its coordinates were Lambert-93 (EPSG:2154); it was corrected and reprojected to WGS84. Catchments come from the IGN BD TOPO V3 WFS (`bassin_versant_topographique`), matched by their main river. Exports live in `data/` (GeoJSON + CSV).

## Capabilities and Constraints

- 18 sensors (`Cpt_01`…`Cpt_18`), 55 hourly time steps, modelled values from 0.1 to 5.6 °C (the original exercise values, −4.9 to 10 °C with random hourly jumps, were rejected as physically implausible and kept in `data/origine/`).
- 22 reaches / 18 named rivers, each tied to one sensor; 5 BD TOPO catchments.
- Timestamps are ISO 8601 UTC (the source layer is named "iso8601Z").
- The basemaps need an internet connection (IGN services). The data is local.

## Evidence on Hand

- `data/cours_eau_wgs84.geojson`, `data/capteurs_wgs84.geojson`, `data/bassins_versants_wgs84.geojson`, `data/mesures_horaires.csv`, `data/donnees.js`.
- Sources: IGN BD TOPO (rivers, catchments), user's sensor network, Hub'Eau January water temperatures (Paillon de Contes at Coaraze 2025, Bévéra at Moulinet 2024), Open-Meteo ERA5 hourly air temperature.
- **The temperatures are modelled**, not measured: water temperature estimated from air temperature, calibrated on two Hub'Eau stations (RMSE about 1.3 °C). The map must say so and must never present them as real measurements.

## Product Principles

1. Truthful values: displayed values are the hourly modelled values. Any visual interpolation must be presented as such.
2. Three questions answered at a glance: near-freezing water, basins, evolution.
3. Every value can be read without hovering (list / table), not only by colour.
4. The method stays visible to anyone who looks: sources, CRS, how the temperatures were modelled.

## Accessibility & Inclusion

The temperature scale must not depend on colour alone (values in text and a readable list). WCAG AA contrast for the interface.
