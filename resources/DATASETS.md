# Historical climate, aerosol and air-quality datasets

Provider catalog for historical climate extremes, atmospheric composition, radiative processes and exposure research. Coverage is indicative and version-dependent; consult each source before downloading. No raw files are hosted here.

## Climate observations

| Dataset | Historical coverage | Domain / resolution | Variables / use | Provider | Access and cautions |
| --- | --- | --- | --- | --- | --- |
| IMD daily gridded temperature | 1951–2024 (documented archive) | India; 1° daily | Tmax, Tmin, Tmean | [Source](https://www.imdpune.gov.in/cmpg/Griddata/Min_1_Bin.html) | Check IMD access and redistribution terms |
| IMD climate data service | Product-dependent | India | Station and gridded climate records | [Source](https://dsp.imdpune.gov.in/) | Registration and charges may apply |
| NOAA GHCN-Daily | Station-dependent | Global stations; daily | Tmax, Tmin, precipitation | [Source](https://www.ncei.noaa.gov/products/land-based-station/global-historical-climatology-network-daily) | Station-specific coverage and quality flags |
| HadCRUT5 | 1850 onward | Global; monthly anomalies | Surface temperature anomalies | [Source](https://hadleyserver.metoffice.gov.uk/hadcrut5/index.html) | Version and ensemble uncertainty matter |
| Berkeley Earth | Product-dependent; global series from 1850 | Global and regional | Temperature anomalies | [Source](https://berkeleyearth.org/data/) | Check version and terms |
| NASA GISTEMP | 1880 onward | Global; monthly | Surface temperature anomalies | [Source](https://data.giss.nasa.gov/gistemp/) | Not daily heatwave data |
| CHIRPS | 1981 onward (version dependent) | Land; rainfall | Precipitation and drought | [Source](https://www.chc.ucsb.edu/data/chirps) | Check version and latitude limits |
| GPCC | Product-dependent | Global land | Gauge-based precipitation | [Source](https://www.dwd.de/EN/ourservices/gpcc/gpcc.html) | Check sampling and product version |

## Reanalysis

| Dataset | Historical coverage | Domain / resolution | Variables / use | Provider | Access and cautions |
| --- | --- | --- | --- | --- | --- |
| ERA5 | 1940 onward | Global; hourly | Temperature, humidity, winds, radiation, PBL | [Source](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels) | CDS account; distinguish ERA5T from final |
| ERA5-Land | 1950 onward | Global land; hourly | Soil moisture, temperature, surface fluxes | [Source](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-land) | CDS account; land-only fields |
| MERRA-2 | 1980 onward | Global; product dependent | Meteorology, aerosol species, AOD | [Source](https://gmao.gsfc.nasa.gov/reanalysis/MERRA-2/) | Earthdata access; collection-specific units |
| CAMS EAC4 | 2003 onward | Global; 3-hourly/monthly products | Aerosol and trace gases | [Source](https://ads.atmosphere.copernicus.eu/datasets/cams-global-reanalysis-eac4) | ADS account; product-specific availability |
| JRA-3Q | 1947/1948 onward depending on product | Global | Meteorology and circulation | [Source](https://jra.kishou.go.jp/JRA-3Q/index_en.html) | Check archive and product coverage |
| NOAA 20th Century Reanalysis | Version dependent | Global | Historical circulation and uncertainty | [Source](https://psl.noaa.gov/data/20thC_Rean/) | Not a direct aerosol observation |

## Atmospheric composition

| Dataset | Historical coverage | Domain / resolution | Variables / use | Provider | Access and cautions |
| --- | --- | --- | --- | --- | --- |
| AERONET | Site-dependent | Ground-based stations | AOD, SSA and inversion products | [Source](https://aeronet.gsfc.nasa.gov/) | Use quality-assured levels; inversion availability differs |
| MODIS MAIAC MCD19A2 v6.1 | Terra/Aqua era; granule-dependent | Land; daily 1 km | Aerosol optical depth | [Source](https://doi.org/10.5067/MODIS/MCD19A2.061) | QA and cloud masks; AOD is not PM2.5 |
| OMI | 2004 onward; product-dependent | Satellite | Absorbing aerosol index, trace gases | [Source](https://earthdata.nasa.gov/) | Search specific OMI product; row anomaly QA |
| TROPOMI | 2018 onward; product-dependent | Satellite | NO2, CO, SO2, aerosol index | [Source](https://dataspace.copernicus.eu/) | Check retrieval QA and product version |
| MISR | 2000 onward; product-dependent | Satellite | Aerosol optical and particle properties | [Source](https://misr.jpl.nasa.gov/) | Earthdata access; sampling limitations |
| CALIPSO | 2006–2023 mission | Satellite lidar | Vertical aerosol and cloud structure | [Source](https://www-calipso.larc.nasa.gov/) | Use appropriate quality screening |
| CERES | 2000 onward; product-dependent | Global satellite-derived | TOA and surface radiation | [Source](https://ceres.larc.nasa.gov/data/) | Flux convention and product version |

## Surface air quality

| Dataset | Historical coverage | Domain / resolution | Variables / use | Provider | Access and cautions |
| --- | --- | --- | --- | --- | --- |
| CPCB CAAQMS | Station-dependent | India; station network | PM2.5, PM10, gases | [Source](https://cpcb.nic.in/) | Check data completeness, station metadata and terms |
| OpenAQ | Station-dependent | Global station data | PM2.5 and gaseous pollutants | [Source](https://openaq.org/) | API access and source-specific terms |
| WHO air quality database | Release-dependent | Global urban observations | Annual pollutant concentrations | [Source](https://www.who.int/data/gho/data/themes/air-pollution/who-air-quality-database) | Annual aggregates, not event-scale |
| ACAG global PM2.5 | Version-dependent historical estimates | Global grids | Annual surface PM2.5 | [Source](https://sites.wustl.edu/acag/datasets/surface-pm2-5/) | Model/satellite estimate; check version |

## Emissions

| Dataset | Historical coverage | Domain / resolution | Variables / use | Provider | Access and cautions |
| --- | --- | --- | --- | --- | --- |
| EDGAR v8.1 air pollutants | 1970–2022 | Global; sectoral | BC, OC, PM2.5, NOx, SO2, NH3 | [Source](https://edgar.jrc.ec.europa.eu/index.php/dataset_ap81) | Check version, sector mapping and terms |
| CEDS | Release-dependent historical series | Global; country/sector/grid | Anthropogenic aerosol and precursor emissions | [Source](https://www.pnnl.gov/projects/ceds) | Pin release and scenario |
| GFED | Version-dependent | Global; fire emissions | Fire emissions and burned area | [Source](https://www.globalfiredata.org/) | Choose version, time resolution and species |
| FINN | Version-dependent | Global; fire emissions | Open biomass burning inventory | [Source](https://www.acom.ucar.edu/Data/fire/) | Avoid double counting with other fire inventories |
| HTAP | Release-dependent | Global regional mosaics | Air pollutant emissions | [Source](https://edgar.jrc.ec.europa.eu/) | Check inventory version and source sectors |
| SMOG India | Study/release-dependent | India; sectoral | Indian anthropogenic emissions | [Source](https://www.climate.iitb.ac.in/) | Institutional starting point; request authorized inventory access |

## Climate simulations

| Dataset | Historical coverage | Domain / resolution | Variables / use | Provider | Access and cautions |
| --- | --- | --- | --- | --- | --- |
| CMIP6 | Historical 1850–2014; SSP generally 2015 onward | Global; model-dependent | Climate and forcing experiments | [Source](https://cds.climate.copernicus.eu/datasets/projections-cmip6) | Record model, member, experiment and grid |
| CORDEX | Experiment-dependent | Regional domains including South Asia | Downscaled climate simulations | [Source](https://cordex.org/) | Record driving GCM and regional model |
| ESGF | Experiment-dependent | Global and regional | CMIP, input4MIPs, model archives | [Source](https://esgf.llnl.gov/) | Versioned files and dataset citations |
| IPCC interactive atlas | Product-dependent | Global and regional | Climate change indicators and projections | [Source](https://interactive-atlas.ipcc.ch/) | Use underlying source for analysis |

## Population and health

| Dataset | Historical coverage | Domain / resolution | Variables / use | Provider | Access and cautions |
| --- | --- | --- | --- | --- | --- |
| GPW | Version-dependent census epochs | Global population grids | Population counts/density | [Source](https://sedac.ciesin.columbia.edu/data/collection/gpw-v4) | Preserve population totals in regridding |
| WorldPop | Product-dependent | Global grids | Population and demographics | [Source](https://www.worldpop.org/) | Distinguish constrained/unconstrained estimates |
| GHSL | Product-dependent multitemporal epochs | Global settlement grids | Population, built-up area, settlement class | [Source](https://human-settlement.emergency.copernicus.eu/) | Specify settlement definition and year |
| VIIRS night lights | 2012 onward; product dependent | Global | Nighttime radiance | [Source](https://eogdata.mines.edu/products/vnl/) | Not a direct urban population classification |
| GH-Dx / GBD | Release-dependent | Country and subnational estimates | Baseline disease burden and risk | [Source](https://ghdx.healthdata.org/) | Access/redistribution rules differ by dataset |
| WHO Global Health Observatory | Indicator-dependent | Global | Mortality and health indicators | [Source](https://www.who.int/data/gho) | Check age and cause definitions |

## Boundary and land data

| Dataset | Historical coverage | Domain / resolution | Variables / use | Provider | Access and cautions |
| --- | --- | --- | --- | --- | --- |
| Natural Earth | Version-dependent | Global vector data | Administrative and physical boundaries | [Source](https://www.naturalearthdata.com/) | Generalized boundaries, not official legal delineation |
| NASA SRTM | 2000 acquisition | Near-global elevation | Topography | [Source](https://www.earthdata.nasa.gov/) | Search SRTM product and resolution |
| ESA WorldCover | 2020, 2021 | Global land cover | Land-cover classes | [Source](https://esa-worldcover.org/) | Version/classification differences |
