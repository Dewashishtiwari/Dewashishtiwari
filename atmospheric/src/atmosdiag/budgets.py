"""Hydrostatic moisture transport and layer energy budgets."""
import numpy as np
from .column import layer_mass

CP = 1004.64


def integrated_moisture_transport(q, u, v, pressure_interfaces_pa):
    """IVT components (kg m-1 s-1); q in kg/kg moist air, winds in m/s.

    Last axis is vertical; no integration through missing layers.
    """
    q,u,v=map(lambda x:np.asarray(x,float),(q,u,v))
    m=layer_mass(pressure_interfaces_pa)
    if not (q.shape==u.shape==v.shape==m.shape):
        raise ValueError("all fields must share the layer shape")
    q=np.where(np.isfinite(q)&(q>=0)&(q<1),q,np.nan)
    u=np.where(np.isfinite(u),u,np.nan)
    v=np.where(np.isfinite(v),v,np.nan)
    x,y=np.sum(q*u*m,axis=-1),np.sum(q*v*m,axis=-1)
    return x,y,np.hypot(x,y)


def radiative_heating(net_down_w_m2, pressure_interfaces_pa):
    """Layer radiative heating in K/day from net downward flux at interfaces.

    Heating is flux entering the layer at the top minus flux leaving at
    the bottom, divided by layer heat capacity per unit area.
    Supports either vertical order, consistent between pressure and flux.
    """
    f,p=np.asarray(net_down_w_m2,float),np.asarray(pressure_interfaces_pa,float)
    if f.shape!=p.shape:
        raise ValueError("flux must be defined at each pressure interface")
    m=layer_mass(p)
    dp=np.diff(p,axis=-1)
    gain=-np.diff(f,axis=-1)*np.sign(dp)
    return np.divide(gain*86400,CP*m,out=np.full(m.shape,np.nan),
                     where=np.isfinite(m)&(m>0)&np.isfinite(gain))
