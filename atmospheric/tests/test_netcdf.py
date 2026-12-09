import tempfile
from pathlib import Path
import unittest
import numpy as np
import xarray as xr
from atmosdiag.cli import main, stations
from atmosdiag.column import G


class NetCDFTests(unittest.TestCase):
    def test_burden_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            ds=xr.Dataset({"bc":(("lat","lev"),[[1e-9,1e-9],[2e-9,2e-9]]),
                           "a":("ilev",[0.,0.,0.]),"b":("ilev",[0.,.5,1.]),
                           "ps":("lat",[100000.,80000.])})
            ds.to_netcdf(root/"model.nc")
            main(["burden",str(root/"model.nc"),str(root/"burden.nc"),"--variable","bc",
                  "--a","a","--b","b","--ps","ps","--level","lev","--interface","ilev"])
            with xr.open_dataset(root/"burden.nc") as out:
                np.testing.assert_allclose(out.column_burden,[1e-9*100000/G,2e-9*80000/G])
    def test_station_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            ds=xr.Dataset({"XLAT":(("Time","y","x"),[[[0.,0.],[1.,1.]]]),
                           "XLONG":(("Time","y","x"),[[[70.,71.],[70.,71.]]]),
                           "PM25":(("Time","y","x"),[[[10.,20.],[30.,40.]]])})
            ds.to_netcdf(root/"wrf.nc")
            (root/"stations.csv").write_text("station,lat,lon\nA,0,71\nB,50,50\n")
            main(["stations",str(root/"wrf.nc"),str(root/"samples.nc"),"--variable","PM25",
                  "--stations",str(root/"stations.csv"),"--max-km","25"])
            with xr.open_dataset(root/"samples.nc") as out:
                self.assertEqual(out.PM25.sel(station="A").item(),20)
                self.assertTrue(np.isnan(out.PM25.sel(station="B").item()))

if __name__=="__main__":
    unittest.main()
