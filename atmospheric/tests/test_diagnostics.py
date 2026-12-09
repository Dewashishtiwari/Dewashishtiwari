import unittest
import numpy as np
from atmosdiag.column import hybrid_pressure,column_burden,layer_mass,G
from atmosdiag.wrf import destagger,mass_height,pressure_levels,station_indices,extract_stations
from atmosdiag.emissions import conservative_mass,cell_area,flux_to_mass,temporal_allocation
from atmosdiag.budgets import integrated_moisture_transport,radiative_heating,CP
from atmosdiag.evaluation import metrics,station_skill
from atmosdiag.exposure import population_weighted,attributable_deaths

class Diagnostics(unittest.TestCase):
    def test_hybrid(self):
        p=hybrid_pressure([0,0,0],[0,.5,1],np.array([100000.,80000.]))
        np.testing.assert_allclose(layer_mass(p).sum(-1),[100000/G,80000/G])
    def test_burden(self):
        p=np.array([0,50000,100000.])
        self.assertAlmostEqual(column_burden([1e-9,1e-9],p),1e-9*100000/G)
        self.assertAlmostEqual(column_burden([1e-9,1e-9],p,[.01,.01],dry_air_basis=True),.99e-9*100000/G)
        self.assertTrue(np.isnan(column_burden([1e-9,np.nan],p)))
        self.assertTrue(np.isnan(column_burden([1e-9,1e-9],[0,100000,50000])))
    def test_stagger(self):
        np.testing.assert_allclose(destagger([0,2,4]),[1,3])
        np.testing.assert_allclose(mass_height([0,0,0],[0,100*G,200*G]),[50,150])
    def test_pressure(self):
        p=np.array([100000.,80000.,50000.])
        v=np.log(p)
        np.testing.assert_allclose(pressure_levels(v,p,[90000,60000]),np.log([90000,60000]))
        self.assertTrue(np.isnan(pressure_levels(v,p,[110000]).item()))
    def test_station(self):
        y=np.array([[0,0],[1,1.]])
        x=np.array([[179,-179],[179,-179.]])
        row,col,d,ok=station_indices(y,x,[0,80],[-179.1,0],30)
        np.testing.assert_array_equal(ok,[True,False])
        self.assertAlmostEqual(extract_stations([[1,2],[3,4]],row,col,ok)[0],2)
    def test_remap(self):
        mass=np.array([[1.,2.],[3.,4.]])
        out,f=conservative_mass(mass,[0,1,2],[70,71,72],[0,2],[70,72])
        self.assertAlmostEqual(out.sum(),10)
        np.testing.assert_allclose(f,1)
    def test_partial_remap(self):
        out,f=conservative_mass([[10.]],[0,2],[70,72],[0,2],[70,71])
        self.assertAlmostEqual(out.item(),5)
        self.assertAlmostEqual(f.item(),.5)
    def test_remap_missing(self):
        out,_=conservative_mass([[np.nan,2.]],[0,1],[0,1,2],[0,1],[0,2])
        self.assertTrue(np.isnan(out.item()))
    def test_area(self):
        self.assertAlmostEqual(cell_area([-90,0,90],[0,180,360]).sum()/(4*np.pi*6371000**2),1)
    def test_time(self):
        np.testing.assert_allclose(temporal_allocation([1,3],[1,2,1]).sum(0),[1,3])
        self.assertEqual(flux_to_mass(.1,10,20),20)
    def test_ivt(self):
        u,v,m=integrated_moisture_transport([.01,.01],[5,5],[0,0],[0,50000,100000])
        self.assertAlmostEqual(m,5000/G)
        self.assertEqual(v,0)
    def test_heating(self):
        p=np.array([0.,50000.,100000.])
        f=np.array([300.,280.,250.])
        h=radiative_heating(f,p)
        self.assertAlmostEqual(np.sum(h*layer_mass(p)*CP/86400),50)
        np.testing.assert_allclose(radiative_heating(f[::-1],p[::-1]),h[::-1])
    def test_skill(self):
        self.assertAlmostEqual(metrics([1,2,3],[1,2,3])["ioa"],1)
        self.assertTrue(np.isnan(station_skill([[1],[2]],[[1],[np.nan]],2)[0]["rmse"]))
    def test_exposure(self):
        self.assertAlmostEqual(population_weighted([10,20],[100,300])[0],17.5)
        self.assertTrue(np.isnan(population_weighted([10,np.nan],[100,300])[0]))
        self.assertAlmostEqual(attributable_deaths(1000,.01,2),5)

if __name__=="__main__":
    unittest.main()
