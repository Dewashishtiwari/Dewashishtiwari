"""NetCDF command-line tools for atmospheric model output."""
import argparse
import csv
from pathlib import Path

import numpy as np
import xarray as xr

from .column import hybrid_pressure, column_burden
from .wrf import station_indices, extract_stations
from .emissions import conservative_mass


def burden(ds, variable, a, b, ps, level, interface, humidity=None):
    """Return column burden on all remaining dimensions."""
    coeff_a, coeff_b = ds[a], ds[b]
    if coeff_a.dims != (interface,) or coeff_b.dims != (interface,):
        raise ValueError("hybrid coefficients must use the interface dimension")
    q, surface = ds[variable], ds[ps]
    if level not in q.dims or set(surface.dims) != set(q.dims)-{level}:
        raise ValueError("surface pressure must share nonvertical dimensions")
    outer = [d for d in q.dims if d != level]
    q, surface = xr.align(q, surface, join="exact")
    pressure = hybrid_pressure(coeff_a.values, coeff_b.values, surface.transpose(*outer).values)
    q = q.transpose(*outer, level)
    h = None
    if humidity:
        q, hh = xr.align(q, ds[humidity], join="exact")
        h = hh.transpose(*outer, level).values
    values = column_burden(q.values, pressure, h, dry_air_basis=bool(humidity))
    result = xr.DataArray(values, dims=outer, coords={d:q.coords[d] for d in outer if d in q.coords},
                          name="column_burden", attrs={"units":"kg m-2","source_variable":variable})
    return result.to_dataset()


def stations(ds, variable, station_csv, max_km):
    """Extract a WRF field at stations from a static XLAT/XLONG grid."""
    field = ds[variable]
    lat, lon = ds["XLAT"], ds["XLONG"]
    for name, coord in (("XLAT",lat),("XLONG",lon)):
        if "Time" in coord.dims:
            first = coord.isel(Time=0,drop=True)
            if not bool(np.isclose(coord, first.broadcast_like(coord), rtol=0, atol=1e-6, equal_nan=True).all()):
                raise ValueError(f"{name}: moving nests are not supported")
            if name == "XLAT":
                lat=first
            else:
                lon=first
    if lat.ndim!=2 or lon.dims!=lat.dims or not set(lat.dims).issubset(field.dims):
        raise ValueError("field must use the XLAT/XLONG mass-grid dimensions")
    with Path(station_csv).open(newline="",encoding="utf-8") as f:
        rows=list(csv.DictReader(f))
    if not rows or any(not row.get("station") for row in rows):
        raise ValueError("CSV must contain station,lat,lon and at least one station")
    names=[row["station"] for row in rows]
    if len(set(names))!=len(names):
        raise ValueError("duplicate station identifiers")
    sy=np.array([float(row["lat"]) for row in rows])
    sx=np.array([float(row["lon"]) for row in rows])
    iy,ix,dist,ok=station_indices(lat.values,lon.values,sy,sx,max_km)
    outer=[d for d in field.dims if d not in lat.dims]
    if "station" in outer:
        raise ValueError("input already contains a station dimension")
    v=extract_stations(field.transpose(*outer,*lat.dims).values,iy,ix,ok)
    coords={d:field.coords[d] for d in outer if d in field.coords}
    coords["station"]=names
    result=xr.Dataset({variable:xr.DataArray(v,dims=outer+["station"],coords=coords,attrs=field.attrs)})
    for name,data in {"station_lat":sy,"station_lon":sx,"distance_km":dist,
                      "grid_row":iy,"grid_col":ix,"accepted":ok.astype(np.int8)}.items():
        result[name]=("station",data)
    result.distance_km.attrs["units"]="km"
    return result


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="command",required=True)
    c=sub.add_parser("burden",help="Integrate aerosol mass on hybrid levels")
    c.add_argument("input");c.add_argument("output")
    c.add_argument("--variable",required=True)
    c.add_argument("--a",required=True,help="Interface a coefficient in Pa")
    c.add_argument("--b",required=True,help="Dimensionless interface b")
    c.add_argument("--ps",required=True,help="Surface pressure in Pa")
    c.add_argument("--level",required=True);c.add_argument("--interface",required=True)
    c.add_argument("--humidity",help="Specific humidity for dry-air-based aerosol mass ratios")
    s=sub.add_parser("stations",help="Extract WRF mass-grid fields")
    s.add_argument("input");s.add_argument("output")
    s.add_argument("--variable",required=True)
    s.add_argument("--stations",required=True,help="CSV columns: station,lat,lon")
    s.add_argument("--max-km",required=True,type=float)
    for a in (c,s):
        a.add_argument("--overwrite",action="store_true")
    a=p.parse_args(argv)
    dst=Path(a.output).resolve()
    if dst==Path(a.input).resolve() or (dst.exists() and not a.overwrite):
        p.error("output must be new, or use --overwrite; never overwrite input")
    try:
        with xr.open_dataset(a.input) as ds:
            if a.command=="burden":
                out=burden(ds,a.variable,a.a,a.b,a.ps,a.level,a.interface,a.humidity)
            else:
                out=stations(ds,a.variable,a.stations,a.max_km)
            out.to_netcdf(dst)
    except (ValueError,KeyError,OSError) as exc:
        p.exit(2,f"error: {exc}\n")
    print(dst)


if __name__=="__main__":
    main()
