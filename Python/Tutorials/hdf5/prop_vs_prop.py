# This is an example of how to plot two properties against one another in all 
# groups in a particular zone

import wnutils.h5 as w5

# Read in input file

my_h5 = w5.H5('my_output1.h5')

# Specify zone labels

zone = ('2','0','0')

# Use keywords to label axis

kws = {'xlabel': 'time (yr)', 'ylabel': '$T_9$'}

# Plot ( t9 is constant in time here )

my_h5.plot_zone_property_vs_property(zone, 'time', 't9', xfactor=3.15e7, **kws)

