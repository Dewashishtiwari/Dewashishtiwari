"""Small WRF post-processing routines without wrf-python."""
import numpy as np
from scipy.spatial import cKDTree

G = 9.80665


def destagger(values, axis=-1):
    """Arithmetic average of adjacent staggered points."""
    x = np.asarray(values, dtype=float)
    axis = axis % x.ndim
    if x.shape[axis] < 2:
        raise ValueError("staggered dimension must have at least two points")
    a, b = [slice(None)]*x.ndim, [slice(None)]*x.ndim
    a[axis], b[axis] = slice(None, -1), slice(1, None)
    return .5*(x[tuple(a)]+x[tuple(b)])


def mass_height(ph, phb, axis=-1):
    """WRF PH+PHB (m2 s-2) -> geometric geopotential height (m) on mass levels."""
    ph, phb = np.asarray(ph, float), np.asarray(phb, float)
    if ph.shape != phb.shape:
        raise ValueError("PH and PHB shape mismatch")
    return destagger((ph+phb)/G, axis)


def pressure_levels(values, pressure_pa, target_pa):
    """Log-pressure interpolation, last axis vertical; no extrapolation.

    Handles ascending or descending profiles. Nonmonotone pressure profiles
    or nonfinite layers are rejected rather than bridged.
    """
    v, p, target = map(lambda x: np.asarray(x,float), (values,pressure_pa,target_pa))
    if v.shape != p.shape or p.ndim < 1 or p.shape[-1] < 2 or target.ndim != 1:
        raise ValueError("invalid profile or target shape")
    if not np.all(np.isfinite(target) & (target>0)):
        raise ValueError("target pressures must be positive and finite")
    out = np.full(v.shape[:-1]+target.shape, np.nan)
    for idx in np.ndindex(v.shape[:-1]):
        x,y=p[idx],v[idx]
        if not np.all(np.isfinite(x)&(x>0)&np.isfinite(y)):
            continue
        if np.all(np.diff(x)<0):
            x,y=x[::-1],y[::-1]
        elif not np.all(np.diff(x)>0):
            continue
        out[idx]=np.interp(np.log(target),np.log(x),y,left=np.nan,right=np.nan)
    return out


def _xyz(lat, lon):
    y,x=np.deg2rad(lat),np.deg2rad(lon)
    return np.stack((np.cos(y)*np.cos(x),np.cos(y)*np.sin(x),np.sin(y)),axis=-1)


def station_indices(lat, lon, station_lat, station_lon, max_distance_km):
    """Nearest grid centres on a sphere, with explicit distance rejection.

    Returns row, column, distance_km and accepted mask. This is a nearest
    centre sampler, not a test of inclusion in the model's exact domain.
    """
    lat,lon,slat,slon=map(lambda x:np.asarray(x,float),(lat,lon,station_lat,station_lon))
    if lat.ndim!=2 or lon.shape!=lat.shape or slat.ndim!=1 or slon.shape!=slat.shape:
        raise ValueError("2D grid and 1D matching station arrays required")
    if not np.isfinite(max_distance_km) or max_distance_km<=0:
        raise ValueError("choose a positive distance cutoff")
    valid=np.isfinite(lat)&np.isfinite(lon)&(np.abs(lat)<=90)
    if not valid.any() or not np.all(np.isfinite(slat)&np.isfinite(slon)&(np.abs(slat)<=90)):
        raise ValueError("invalid coordinates")
    rows,cols=np.where(valid)
    tree=cKDTree(_xyz(lat[valid],lon[valid]))
    chord,i=tree.query(_xyz(slat,slon))
    km=6371.*2*np.arcsin(np.clip(chord/2,0,1))
    return rows[i],cols[i],km,km<=max_distance_km


def extract_stations(field, rows, cols, accepted):
    """Sample fields with horizontal dimensions last; rejected stations -> NaN."""
    x=np.asarray(field,float)
    return np.where(np.asarray(accepted,bool),x[...,rows,cols],np.nan)
