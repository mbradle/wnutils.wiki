# This is an example of how to plot properties against one another

import wnutils.xml as wx

# Read in input file

my_xml = wx.Xml('my_output1.xml')

# Set plotting methods

kw = {'xlabel':'time (s)', 'ylabel':'$T_9$'}
kws = {'savefig':('prop_vs_prop.png', {'bbox_inches':'tight'})}

# Set plot parameters

my_params = {'lines.linewidth': 2, 'font.size': 14}

# Plot

my_xml.plot_property_vs_property('time', 't9', rcParams=my_params, **kw, **kws)
