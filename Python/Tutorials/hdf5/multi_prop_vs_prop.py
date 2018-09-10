# This is an example how to plot properties against properties given a specific
# zone label in multiple HDF5 files

import wnutils.multi_h5 as m5

# Read in multiple input files

my_multi_h5 = m5.Multi_H5(['my_output1.h5','my_output2.h5'])

# Specify zone labels

zone = ('0','0','0')

# Plot

my_multi_h5.plot_zone_property_vs_property(zone, 'time',
            ('exposure', 'n'))

