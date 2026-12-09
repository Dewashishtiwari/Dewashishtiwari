# Atmospheric aerosols, climate and extreme heat: reading notes

A short reference list organized by physical process rather than by year. It complements the [data archive](DATASETS.md) and [model directory](MODELS.md).

## Aerosol radiative effects

- [IPCC AR6 WGI Chapter 7 — The Earth's energy budget, climate feedbacks and climate sensitivity](https://www.ipcc.ch/report/ar6/wg1/chapter/chapter-7/). Definitions of radiative forcing, rapid adjustments and aerosol–radiation/cloud interactions.
- [Decomposing the effective radiative forcing of anthropogenic aerosols based on CMIP6 Earth system models (2024)](https://doi.org/10.5194/acp-24-7837-2024). Useful for interpreting prescribed-SST experiments and the distinction between aerosol forcing components.
- [Bond et al. (2013), Bounding the role of black carbon in the climate system](https://doi.org/10.1002/jgrd.50171). Assessment of black carbon sources, radiative effects and associated uncertainty.
- [Tiwari et al. (2026), Black carbon aerosols intensified India's 2015 mega heatwave and expanded heat stress exposure](https://doi.org/10.1038/s43247-026-04157-9). Regional aerosol–heat research; associated simulation data are listed on the profile.

AOD, AAOD, column BC burden and BC emissions are distinct quantities. Absorption affects atmospheric heating and changes the surface energy budget; the surface temperature response also depends on circulation, turbulent exchange, clouds and land conditions.

## Heat extremes and atmospheric moisture

- [IPCC AR6 WGI Chapter 11 — Weather and climate extreme events in a changing climate](https://www.ipcc.ch/report/ar6/wg1/chapter/chapter-11/).
- [Stull (2011), Wet-bulb temperature from relative humidity and air temperature](https://doi.org/10.1175/JAMC-D-11-0143.1). Explicit approximation and applicability domain.
- [Bolton (1980), The computation of equivalent potential temperature](https://doi.org/10.1175/1520-0493(1980)108%3C1046:TCOEPT%3E2.0.CO;2). Saturation vapor pressure approximation used in the reference humidity routine.
- [ETCCDI indices](https://etccdi.pacificclimate.org/list_27_indices.shtml). Standard index definitions; document any departures in event-based heatwave analyses.

Dry heat and humid heat metrics answer different physical questions. Wet-bulb temperature should use temporally coincident temperature and humidity, and the choice of pressure-dependent or empirical method matters.

## Compound extremes

- [IPCC AR6 WGI Chapter 11, compound events](https://www.ipcc.ch/report/ar6/wg1/chapter/chapter-11/).
- [Tiwari et al. (2026), High risk from coincidence of extremes in particulate matter and heat in India](https://doi.org/10.1088/1748-9326/ae2346).

When comparing coincident extremes, preserve paired samples and distinguish marginal exceedance rates from dependence. Seasonal co-variation alone is not evidence of an aerosol causal effect.

## Model diagnostics and statistical inference

- [WRF output variables](https://www2.mmm.ucar.edu/wrf/site/documentation/users_guide/output_variables.html). Units, variable definitions and staggering conventions.
- [Sen (1968), Estimates of the regression coefficient based on Kendall's tau](https://doi.org/10.1080/01621459.1968.10480934). Robust slope estimation.
- [CF metadata conventions](https://cfconventions.org/). Time bounds, coordinates, cell methods and physical units.
- [xESMF regridding](https://xesmf.readthedocs.io/). Select remapping according to whether the quantity is intensive or extensive.

For paired simulations, retain experiment and ensemble identifiers. Estimate responses on the same temporal and spatial support; consider autocorrelation, field significance and ensemble uncertainty before drawing regional conclusions.
