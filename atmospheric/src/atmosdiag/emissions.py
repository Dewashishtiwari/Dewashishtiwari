"""Conservative remapping of extensive emissions on spherical rectilinear grids."""
import numpy as np

R = 6371000.


def _edges(x, latitude=False):
    x=np.asarray(x,float)
    if x.ndim!=1 or x.size<2 or not np.isfinite(x).all() or not np.all(np.diff(x)>0):
        raise ValueError("edges must be finite, 1D and strictly increasing")
    if latitude and np.any(np.abs(x)>90):
        raise ValueError("latitude outside [-90,90]")
    if not latitude and x[-1]-x[0]>360:
        raise ValueError("longitude span exceeds 360 degrees")
    return x


def cell_area(lat_edges, lon_edges):
    """Cell area (m2); increasing latitude and unwrapped longitude bounds."""
    y,x=_edges(lat_edges,True),_edges(lon_edges)
    return R**2*np.diff(np.sin(np.deg2rad(y)))[:,None]*np.diff(np.deg2rad(x))[None,:]


def _overlap(src,dst):
    return np.maximum(0,np.minimum(dst[1:,None],src[None,1:])-
                      np.maximum(dst[:-1,None],src[None,:-1]))


def conservative_mass(mass, src_lat, src_lon, dst_lat, dst_lon):
    """Redistribute extensive mass by spherical overlap.

    Last two axes are source lat/lon. Cells are assumed uniform internally.
    All bounds must use the same unwrapped longitude convention (no cyclic
    wrapping). Partial target domains legitimately retain less mass.
    Missing source cells propagate to overlapping target cells.
    Returns remapped mass and fraction of each source cell covered.
    """
    sy,dy=map(lambda a:np.sin(np.deg2rad(_edges(a,True))),(src_lat,dst_lat))
    sx,dx=map(lambda a:np.deg2rad(_edges(a)),(src_lon,dst_lon))
    m=np.asarray(mass,float)
    if m.shape[-2:]!=(sy.size-1,sx.size-1):
        raise ValueError("mass shape does not match source edges")
    wy=_overlap(sy,dy)/np.diff(sy)[None,:]
    wx=_overlap(sx,dx)/np.diff(sx)[None,:]
    good=np.isfinite(m)
    if np.any(m[good]<0):
        raise ValueError("mass must be nonnegative")
    out=np.einsum("ai,...ij,bj->...ab",wy,np.where(good,m,0),wx,optimize=True)
    missing=np.einsum("ai,...ij,bj->...ab",wy,(~good).astype(float),wx,optimize=True)
    covered=wy.sum(0)[:,None]*wx.sum(0)[None,:]
    return np.where(missing>0,np.nan,out),covered


def flux_to_mass(flux_kg_m2_s, area_m2, seconds):
    """Convert interval-mean flux to kg per cell; seconds broadcasts."""
    f,a,t=map(lambda x:np.asarray(x,float),(flux_kg_m2_s,area_m2,seconds))
    if np.any(a<=0) or not np.isfinite(a).all() or np.any(t<=0) or not np.isfinite(t).all():
        raise ValueError("positive finite area and duration required")
    if np.any(f[np.isfinite(f)]<0):
        raise ValueError("emission flux cannot be negative")
    return f*a*t


def temporal_allocation(total_mass, weights):
    """Allocate mass to time bins by nonnegative weights; time dimension first.

    Weights are mass fractions after normalization, not rates; divide by
    interval duration and grid area to obtain a flux.
    """
    m,w=np.asarray(total_mass,float),np.asarray(weights,float)
    if w.ndim!=1 or w.size==0 or not np.all(np.isfinite(w)&(w>=0)) or w.sum()<=0:
        raise ValueError("nonnegative time weights with positive sum required")
    if np.any(m[np.isfinite(m)]<0):
        raise ValueError("negative total emission mass")
    return (w/w.sum()).reshape((-1,)+(1,)*m.ndim)*m
