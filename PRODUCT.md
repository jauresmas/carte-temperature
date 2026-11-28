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

An interactive web map showing water temperature along 22 river reaches in the Roya, Bévéra and Menton coastal basins (Alpes-Maritimes), driven by 18 sensors, day by day and hour by hour over the whole year 2023 (365 days, 8,760 hours). A year timeline plays the series back day by day; any day can be opened hour by hour. The river symbology follows a diverging cold/neutral/warm scale.
Success means a reader understands, without explanation: (1) where and when the water gets close to freezing (below 1 °C) and where and when it exceeds 19 °C (thermal stress for brown trout), (2) the contrasts between basins and between upstream and downstream, (3) the seasonal cycle and its episodes, (4) how far the modelled values can be trusted, by comparing them with the two real measuring stations in the area.

## Positioning

Each reach in the BD TOPO hydrography is tied to its own sensor, and its own BD TOPO topographic catchment. The map shows the time series on the real network geometry, not as interpolated points.

## Operating Context

Data was prepared in QGIS. The river layer was declared EPSG:4326 but its coordinates were Lambert-93 (EPSG:2154); it was corrected and reprojected to WGS84. Catchments come from the IGN BD TOPO V3 WFS (`bassin_versant_topographique`), matched by their main river. Exports live in `data/` (GeoJSON + CSV).

## Capabilities and Constraints

- 18 sensors (`Cpt_01`…`Cpt_18`), 8,760 hourly time steps in 2023, modelled values from 0 to 20.4 °C. The original exercise values (55 hours of January 2025, −4.9 to 10 °C with random hourly jumps) were rejected as physically implausible and kept in `data/origine/`; the January version of the map is tagged `v1-janvier-2025` in Git.
- Two Hub'Eau stations inside the area measured in 2023: Bévéra at Moulinet (May–December) and Roya at Breil-sur-Roya (15 days, late August–September). They are shown on the map with measured vs estimated curves.
- 22 reaches / 18 named rivers, each tied to one sensor; 5 BD TOPO catchments.
- Timestamps are ISO 8601 UTC; days are UTC days.
- The basemaps need an internet connection (IGN services). The data is local.

## Evidence on Hand

- `data/donnees.js`, `data/horaire_2023.js`, `data/temperatures_horaires_2023.csv`, `data/temperatures_journalieres_2023.csv`, `data/temperatures_journalieres_2023.gpkg`, `data/stations_mesure_2023.csv`, `data/validation_stations.csv`, `data/references/`.
- Sources: IGN BD TOPO (rivers, catchments), user's sensor network, 19 Hub'Eau water temperature stations (Alpes-Maritimes and Alpes-de-Haute-Provence, 2023 and 2025), Open-Meteo ERA5 hourly air temperature.
- **The temperatures are modelled**, not measured: a Mohseni logistic air-to-water model with an altitude term, calibrated on 16 stations and validated leave-one-station-out (daily RMSE 1.0 °C at Moulinet, 1.4 °C at Breil). Uncertainty shown as ±1.5 °C, ±2.5 °C above 1,500 m. Summer peaks in low valleys are underestimated, so days above 19 °C are a minimum. The map must say so and must never present them as real measurements.

## Product Principles

1. Truthful values: displayed values are the hourly modelled values. Any visual interpolation must be presented as such.
2. Questions answered at a glance: near-freezing water, water above 19 °C, basins, seasonal evolution, trust in the model.
3. Every value can be read without hovering (list / table), not only by colour.
4. The method stays visible to anyone who looks: sources, CRS, how the temperatures were modelled.

## Accessibility & Inclusion

The temperature scale must not depend on colour alone (values in text and a readable list). WCAG AA contrast for the interface.
