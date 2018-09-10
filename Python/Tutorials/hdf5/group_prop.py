# This is an example of how to plot properties of a given group

import wnutils.h5 as w5

# Read in input file

my_h5 = w5.H5('my_output1.h5')

# Plot

my_h5.plot_group_property_in_zones('Step 00125', 't9')

