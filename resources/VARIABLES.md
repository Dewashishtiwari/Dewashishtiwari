# Atmospheric process diagnostics

Working crosswalk for commonly used fields. These are representative names, not a universal schema; always inspect the actual NetCDF attributes and model configuration.

| Process | ERA5 / CF examples | WRF examples | Diagnostic |
| --- | --- | --- | --- |
| Near-surface temperature | t2m / tas, tasmax, tasmin | T2 | Seasonal mean, TXx, hot-day exceedance |
| Near-surface moisture | d2m / hurs, huss | Q2, PSFC, T2 | Relative humidity, wet-bulb temperature |
| Surface solar radiation | ssrd, ssr / rsds, rsus | SWDOWN, reflected SW if archived | Net shortwave radiation |
| Surface longwave radiation | str / rlds, rlus | GLW, outgoing LW if archived | Net longwave radiation |
| Turbulent exchange | sshf, slhf / hfss, hfls | HFX, LH | Sensible and latent heat, Bowen ratio |
| Boundary layer | blh | PBLH | Mixed-layer depth and pollutant dilution |
| Circulation | u, v, w / ua, va, wap | U, V, W | Horizontal advection, vertical motion |
| Geopotential | z / zg | PH, PHB | Height and pressure-level circulation |
| Soil moisture | swvl1, swvl2 / mrsos | SMOIS | Land–atmosphere coupling |
| Surface pressure | sp / ps | PSFC | RH, air density and pressure coordinates |
| Aerosol optical properties | product-specific / od550aer, abs550aer | chemistry-dependent | AOD, AAOD and aerosol absorption |
| Radiative energy at TOA | tsr, ttr / rsdt, rsut, rlut | configuration-dependent | Net incoming energy |

## Conventions to check

ERA5 accumulated radiation and turbulent flux variables are often expressed in J m−2 over a stated accumulation interval; convert to W m−2 using the time bounds. Do not treat all products as hourly accumulations without inspecting their metadata. WRF instantaneous fluxes generally use W m−2, but check the variable descriptions and sign conventions. Positive upward turbulent heat flux is used in the reference surface budget, while ERA5 commonly uses a positive-downward convention.

WRF U and V may be staggered, and wind components can be grid-relative rather than earth-relative. Interpolate and rotate appropriately before regional transport analysis. Model pressure and geopotential may require combining perturbation and base-state fields.

Do not use total aerosol extinction as absorption or assume surface PM₂.₅ is directly proportional to aerosol optical depth. Use chemistry-mechanism documentation for PM₂.₅ component sums, aerosol water and size cuts.

References: [WRF output variable documentation](https://www2.mmm.ucar.edu/wrf/site/documentation/users_guide/output_variables.html), [ERA5 single levels](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels), [CF conventions](https://cfconventions.org/).
