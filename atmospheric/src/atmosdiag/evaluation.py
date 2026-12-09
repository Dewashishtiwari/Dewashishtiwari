"""Model skill for paired samples and station coverage."""
import numpy as np


def metrics(observed, model):
    """NMB (%), RMSE, MAE, Pearson r, and Willmott index."""
    o,m=np.asarray(observed,float),np.asarray(model,float)
    if o.shape!=m.shape:
        raise ValueError("inputs must be aligned")
    valid=np.isfinite(o)&np.isfinite(m)
    o,m=o[valid],m[valid]
    keys=("bias","nmb","rmse","mae","r","ioa")
    result=dict(n=int(o.size),**dict.fromkeys(keys,np.nan))
    if not o.size:
        return result
    d=m-o
    result.update(bias=float(d.mean()),rmse=float(np.sqrt(np.mean(d*d))),
                  mae=float(np.mean(np.abs(d))))
    if o.sum()!=0:
        result["nmb"]=float(100*d.sum()/o.sum())
    if o.size>1 and o.std()>0 and m.std()>0:
        result["r"]=float(np.corrcoef(o,m)[0,1])
    denominator=np.sum((np.abs(m-o.mean())+np.abs(o-o.mean()))**2)
    if denominator>0:
        result["ioa"]=float(1-np.sum(d*d)/denominator)
    return result


def station_skill(observed, model, min_pairs=30, min_fraction=.75):
    """Time x station arrays; station-level metrics, fixed shared time axis."""
    o,m=np.asarray(observed,float),np.asarray(model,float)
    if o.ndim!=2 or m.shape!=o.shape or o.shape[0]==0:
        raise ValueError("nonempty matching time x station arrays required")
    if min_pairs<1 or not 0<min_fraction<=1:
        raise ValueError("invalid coverage criteria")
    result=[]
    for i in range(o.shape[1]):
        r=metrics(o[:,i],m[:,i])
        r.update(station=i,coverage=r["n"]/o.shape[0])
        if r["n"]<min_pairs or r["coverage"]<min_fraction:
            for k in ("bias","nmb","rmse","mae","r","ioa"):
                r[k]=np.nan
        result.append(r)
    return result
