import numpy as np
from scipy import interpolate

def set_arrays(reaction):
    ct9 = {}
    cl_rhoe = {}
    cl_rate = {}

    data = reaction.data
    for h in data:
        if h[0] == 't9':
            ct9[h] = data[h]
        elif h[0] == 'log10_rhoe':
            cl_rhoe[h] = data[h]
        elif h[0] == 'log10_rate':
            cl_rate[h] = data[h]

    t9 = np.zeros(len(ct9))
    log10_rhoe = np.zeros(len(cl_rhoe))
    log10_rate = np.zeros((len(ct9), len(cl_rhoe)))

    for h in ct9:
        t9[int(h[1])] = float(ct9[h]) 
        
    for h in cl_rhoe:
        log10_rhoe[int(h[1])] = float(cl_rhoe[h]) 
        
    for h in cl_rate:
        log10_rate[int(h[1]), int(h[2])] = float(cl_rate[h]) 

    return (t9, log10_rhoe, log10_rate)

def compute_2d_weak_rate(r, t9, rhoe):
    lrhoe = np.log10(rhoe)
    t9a, log10_rhoe, log10_rate = set_arrays(r)
    f = interpolate.interp2d(log10_rhoe, t9a, log10_rate)
    return np.power(10.,f(t9, lrhoe)[0])

