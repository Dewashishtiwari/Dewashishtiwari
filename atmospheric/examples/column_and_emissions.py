"""Analytical checks with synthetic inputs, not observations."""
import numpy as np
from atmosdiag.column import hybrid_pressure,column_burden
from atmosdiag.emissions import conservative_mass
from atmosdiag.budgets import radiative_heating,integrated_moisture_transport

p=hybrid_pressure([0,0,0],[0,.5,1],np.array(100000.))
q=np.array([1e-9,1e-9])
print("BC column (kg/m2):",column_burden(q,p))
mass=np.array([[100.,200.],[300.,400.]])
out,covered=conservative_mass(mass,[0,1,2],[70,71,72],[0,2],[70,72])
print("Input and output emission mass (kg):",mass.sum(),out.sum())
print("Radiative heating (K/day):",radiative_heating([300,280,250],p))
print("IVT (kg/m/s):",integrated_moisture_transport([.01,.01],[5,5],[0,0],p))
