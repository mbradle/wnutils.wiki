# This is an example of how to plot mass fractions against a property for
# a given zone

import wnutils.h5 as w5

# Read in input file

my_h5 = w5.H5('my_output1.h5')

# Specify zone

zone = ('1','0','0')

# Specify species 

species = ['he4','c12','o16']

# Specifying multiple keywords to illustrate this feature for Python 3 

kwa = {'xlim': [1,1.e5], 'ylim': [1.e-5,1]}
kwb = {'xscale': 'log', 'yscale': 'log', 'xfactor': 3.15e7}
kwc = {'xlabel': 'time (yr)', 'use_latex_names': True, 
      'title': 'Mass Fraction vs time for $^{4}He$ $^{12}C$ and $^{16}O$'}

kws = {**kwa,**kwb,**kwc}

# Plot

my_h5.plot_zone_mass_fractions_vs_property( zone, 'time', species, **kws)

