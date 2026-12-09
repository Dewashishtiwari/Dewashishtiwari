"""Population-weighted exposure and attributable fractions.

Relative risks must come from an appropriate published exposure-response
function. These routines do not implement a particular GBD risk curve.
"""
import numpy as np


def population_weighted(concentration, population, min_coverage=.95):
    """Return weighted exposure and fraction of population covered."""
    c,p=np.asarray(concentration,float),np.asarray(population,float)
    if c.shape!=p.shape or not np.all(np.isfinite(p)&(p>=0)):
        raise ValueError("matching finite nonnegative population required")
    if not 0<min_coverage<=1:
        raise ValueError("invalid coverage")
    valid=np.isfinite(c)&(c>=0)
    total=p.sum()
    covered=p[valid].sum()
    coverage=covered/total if total>0 else np.nan
    return (float(np.sum(c[valid]*p[valid])/covered)
            if covered>0 and coverage>=min_coverage else np.nan,float(coverage))


def attributable_deaths(population, baseline_rate_per_person_year, relative_risk):
    """Expected annual deaths = P * baseline rate * (1 - 1/RR).

    Inputs are matched age/cause/grid arrays or broadcast-compatible.
    Baseline rate refers to observed all-exposure mortality in the same
    population. RR is relative to the selected counterfactual.
    """
    p,b,r=np.broadcast_arrays(*map(lambda x:np.asarray(x,float),
                                   (population,baseline_rate_per_person_year,relative_risk)))
    valid=np.isfinite(p)&np.isfinite(b)&np.isfinite(r)&(p>=0)&(b>=0)&(r>=1)
    return np.where(valid,p*b*(1-1/np.where(valid,r,1)),np.nan)
