# Atmospheric modelling

Python routines for WRF-Chem, hybrid-coordinate climate models, emissions and atmospheric budgets.

```bash
cd atmospheric
python -m pip install -e .
python -m unittest discover -s tests -v
python examples/column_and_emissions.py
```

| File | Input | Output |
| --- | --- | --- |
| [wrf.py](src/atmosdiag/wrf.py) | WRF pressure, geopotential, station coordinates | Mass-level height, station samples, pressure-level interpolation |
| [column.py](src/atmosdiag/column.py) | Hybrid interface coefficients, surface pressure, aerosol mixing ratios | Layer air mass, column burden |
| [emissions.py](src/atmosdiag/emissions.py) | Rectilinear cell bounds, emissions | Conservative mass remapping, temporal allocation |
| [budgets.py](src/atmosdiag/budgets.py) | Pressure layers, winds, humidity and radiative fluxes | Moisture transport, atmospheric heating |
| [evaluation.py](src/atmosdiag/evaluation.py) | Matched model and station observations | Bias, error, skill and paired sampling |
| [vulnerability.py](src/atmosdiag/vulnerability.py) | Regional indicators, weights and directions | TOPSIS scores, ranks and weight sensitivity |
| [exposure.py](src/atmosdiag/exposure.py) | Population, concentration, baseline rates and relative risks | Population-weighted exposure and attributable burden |

```python
from atmosdiag.column import hybrid_pressure, column_burden

# a: Pa, b: dimensionless, ps: Pa, q: kg aerosol / kg moist air
p = hybrid_pressure(a, b, ps)
burden = column_burden(q, p)
```

## NetCDF files

```bash
python -m atmosdiag.cli burden model.nc bc_column.nc \
    --variable BC --a hyai --b hybi --ps aps --level lev --interface ilev

python -m atmosdiag.cli stations wrfout.nc stations.nc \
    --variable PM25 --stations stations.csv --max-km 25
```

Use the variable names in the actual files. The burden command expects kg/kg mass ratios, Pa for both surface pressure and the a coefficient, and dimensionless b. The station CSV must contain `station,lat,lon`. WRF moving nests and staggered fields are not supported.

## Regional vulnerability

```bash
python examples/topsis_vulnerability.py examples/vulnerability_indicators.csv \
    examples/vulnerability_weights.json vulnerability.csv
```

The sample indicators are synthetic. A positive direction means higher vulnerability, a negative direction means lower vulnerability. The equal weights are illustrative, not empirically estimated. TOPSIS scores are relative to the selected regions and indicators, not mortality probabilities. The weight sensitivity analysis uses Dirichlet draws and keeps the comparison set fixed; it does not capture measurement or indicator-selection uncertainty. For comparisons across years, use a consistent comparison set and normalization strategy.

Array conventions: vertical dimension last for column calculations; latitude and longitude last for emissions. SI units unless noted. Missing layers are not interpreted as zero burden. See each function's docstring for the exact input convention.

The examples are synthetic tests of the numerical methods. These scripts are independent reference implementations, not reproduction code for the linked publications or model-specific validated adapters. Check actual model metadata (especially dry-air versus moist-air mixing ratios, hybrid coefficients and flux direction). No model binaries or restricted data are included.

[Research data](https://github.com/Dewashishtiwari#research-data) · [Dataset archive](../resources/DATASETS.md) · [MIT license](../LICENSE)
