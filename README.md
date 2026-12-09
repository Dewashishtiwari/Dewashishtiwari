# Dewashish Tiwari

Aerosols, atmospheric chemistry and climate | IIT Bombay

[Website](https://dewashishtiwari.github.io) · [Google Scholar](https://scholar.google.com/citations?user=yhNojn8AAAAJ) · [ORCID](https://orcid.org/0000-0001-9033-0799)

## Code

[**Atmospheric modelling**](atmospheric/) — WRF station extraction and pressure interpolation, hybrid-coordinate aerosol burden, conservative emissions, moisture transport, radiative heating, model skill and exposure calculations.

[**Heatwaves**](https://github.com/Dewashishtiwari/Heatwaves) — Python scripts for heat extremes, aerosol experiments and heat–PM₂.₅ events.

```bash
git clone https://github.com/Dewashishtiwari/Heatwaves.git
cd Heatwaves
python -m pip install -r requirements.txt
python examples/make_demo_data.py demo
python -m science.cli compound demo/heat.nc demo/pm.nc demo/joint.nc --baseline 1981:2010 --evaluation 2011:2020
```

| Script | Purpose |
| --- | --- |
| [compound_grid.py](https://github.com/Dewashishtiwari/Heatwaves/blob/main/science/compound_grid.py) | Joint heat–PM₂.₅ exceedances with bootstrap intervals |
| [paired_grid.py](https://github.com/Dewashishtiwari/Heatwaves/blob/main/science/paired_grid.py) | Paired seasonal model responses |
| [radiation.py](https://github.com/Dewashishtiwari/Heatwaves/blob/main/science/radiation.py) | Aerosol experiments and energy balance |
| [heat.py](https://github.com/Dewashishtiwari/Heatwaves/blob/main/science/heat.py) | Heatwave and wet-bulb calculations |
| [wrf.py](https://github.com/Dewashishtiwari/Heatwaves/blob/main/science/wrf.py) | WRF output processing |
| [All scripts and tests](https://github.com/Dewashishtiwari/Heatwaves) | NetCDF examples and other diagnostics |

## Publications

1. **Tiwari, D.**, Sharma, A., Dhasmana, M., Mondal, A., & Venkataraman, C. (2026). [Black carbon aerosols intensified India’s 2015 mega heatwave and expanded heat stress exposure](https://doi.org/10.1038/s43247-026-04157-9). *Communications Earth & Environment*.
2. **Tiwari, D.**, Mondal, A., Balasubramanian, S., Anand, A., Maji, S., & Venkataraman, C. (2026). [High risk from coincidence of extremes in particulate matter and heat in India](https://doi.org/10.1088/1748-9326/ae2346). *Environmental Research Letters*, 21(7), 074005.
3. Barman, N., Gokhale, S., & **Tiwari, D.** (2024). [Impact of boundary layer parameterizations on simulated seasonal meteorology over North-East India](https://doi.org/10.1016/j.dynatmoce.2024.101505). *Dynamics of Atmospheres and Oceans*, 108.
4. Venkataraman, C., Anand, A., Maji, S., Barman, N., **Tiwari, D.**, et al. (2024). [Drivers of PM₂.₅ Episodes and Exceedance in India: A Synthesis From the COALESCE Network](https://doi.org/10.1029/2024JD040834). *Journal of Geophysical Research: Atmospheres*, 129.

## Research data

- [District-level PM₂.₅ pollution and WBGT hazard and vulnerability levels across India](https://doi.org/10.5281/zenodo.14956180) (2025). Zenodo.
- [Paired WRF-Chem simulations with and without aerosol effects for assessment of heat stress](https://doi.org/10.5281/zenodo.20757232) (2026). Zenodo.

## Resources

[Data archives](resources/DATASETS.md) · [Models and software](resources/MODELS.md) · [Variable names and units](resources/VARIABLES.md) · [References](resources/READING.md)

The scripts are reference implementations. Example inputs are synthetic; published research datasets are linked separately.
