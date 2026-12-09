"""Hybrid-coordinate pressure and mass integration."""
import numpy as np

G = 9.80665


def hybrid_pressure(a_pa, b, surface_pressure_pa):
    """Interface pressures p=a+b*ps; vertical dimension last.

    For CF dimensionless a, supply a*p0 in Pa instead. Use interface
    coefficients, not full-level coefficients.
    """
    a, b, ps = map(lambda x: np.asarray(x, dtype=float),
                   (a_pa, b, surface_pressure_pa))
    if a.ndim != 1 or b.shape != a.shape or a.size < 2:
        raise ValueError("a and b must be matching 1D interface arrays")
    if not np.isfinite(a).all() or not np.isfinite(b).all():
        raise ValueError("nonfinite hybrid coefficients")
    if np.any((b < 0) | (b > 1)) or np.any(a < 0):
        raise ValueError("invalid hybrid coefficients")
    p = a + ps[..., None]*b
    return np.where((np.isfinite(ps) & (ps > 0))[..., None], p, np.nan)


def layer_mass(interface_pressure_pa):
    """Hydrostatic moist-air mass per area (kg m-2), either vertical order."""
    p = np.asarray(interface_pressure_pa, dtype=float)
    if p.ndim < 1 or p.shape[-1] < 2:
        raise ValueError("at least two interfaces required")
    dp = np.diff(p, axis=-1)
    ok = (np.all(np.isfinite(p) & (p >= 0), axis=-1) &
          (np.all(dp > 0, axis=-1) | np.all(dp < 0, axis=-1)))
    return np.where(ok[..., None], np.abs(dp)/G, np.nan)


def column_burden(q, interface_pressure_pa, specific_humidity=None,
                  *, dry_air_basis=False):
    """Aerosol mass (kg m-2) for q in kg/kg; last axis is layer.

    Moist-air basis: integrate q*dp/g.
    Dry-air basis: integrate q*(1-specific_humidity)*dp/g.
    Specific humidity is water vapor mass per moist-air mass; neglect
    condensate mass. Incomplete or invalid columns return NaN.
    """
    q = np.asarray(q, dtype=float)
    mass = layer_mass(interface_pressure_pa)
    if q.shape != mass.shape:
        raise ValueError("mixing ratios and pressure layers must match")
    if dry_air_basis:
        if specific_humidity is None:
            raise ValueError("dry-air mixing ratios require specific humidity")
        h = np.asarray(specific_humidity, dtype=float)
        if h.shape != q.shape:
            raise ValueError("humidity must match layer shape")
        mass = mass*np.where((h >= 0) & (h < 1), 1-h, np.nan)
    elif specific_humidity is not None:
        raise ValueError("humidity correction applies only to dry-air basis")
    return np.sum(np.where((q >= 0) & np.isfinite(q), q*mass, np.nan), axis=-1)
