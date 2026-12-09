# Reproducible research workflows

## 1. Dry and humid heat extremes
Select a daily dataset and document calendar, local-day convention and temperature units. Define fixed baseline and percentile window; calculate TXx and seasonal means separately from consecutive-event metrics. Use coincident temperature and humidity for wet-bulb diagnostics. Compare alternative baselines and event duration. Check land masks and seasonal completeness. For a working example see [Heatwaves](https://github.com/Dewashishtiwari/Heatwaves).

## 2. Aerosol–climate process diagnostics
Collocate AAOD, AOD, SSA, BC emissions and meteorological fields. Separate column absorption from surface concentrations. Examine shortwave and longwave energy, sensible and latent heat, soil moisture, PBL height, circulation and humidity. Confirm flux sign conventions and whether accumulations require conversion to W m-2. Distinguish coupled climate response from experimentally diagnosed forcing. Use independent observations where feasible and quantify ensemble spread.

## 3. WRF-Chem and other model evaluation
Pin source revision, compiler and configuration; archive namelists without credentials. Record emissions, boundary and initial conditions, meteorological forcing, chemistry options and aerosol schemes. Align station location, local time and measurement support. Report valid pairs, NMB, RMSE, correlation and IOA with seasonal stratification; check bias, representativeness and sensitivity to missingness.

## 4. Compound heat and air pollution
Align daily observations or model grids. Define dry/moist heat and PM2.5 thresholds before computing joint occurrence. Compare empirical joint probability against marginal independence. Quantify dependence and uncertainty using temporal block resampling or an appropriate statistical model. Distinguish hazard, exposure and vulnerability.

## 5. Exposure and population health
Use matched concentration, population and mortality years where available. Preserve extensive population counts during aggregation. Explicitly document urban/rural classification, age groups, cause-specific baseline rates, exposure-response function, theoretical minimum exposure and uncertainty draws. Avoid interpreting population-weighted exposure as individual exposure.

## 6. Historical data acquisition checklist
Record the source URL and product identifier, version, requested dates, coordinates, variables, temporal and spatial resolution, units, calendar, quality flags, license, retrieval date and SHA-256 checksum. Store large files outside Git; use a manifest and versioned analysis scripts. Do not embed authentication tokens or redistribute restricted archives.

## Suggested manifest fields

```text
dataset_id, provider, version, source_url, access_date, time_start, time_end,
variables, grid, units, calendar, license, local_path, sha256, processing_notes
```

## Release checklist
Publish only cleared research code and data. Include a license, environment, README, citation metadata, minimal sample, tests, methods and reproducibility instructions. Archive mature releases with a DOI and distinguish reference utilities from validated publication code.
