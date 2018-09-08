# This is an example of how to plot properties against one another using
# multiple files

import wnutils.multi_xml as mx
import math

# Read in multiple input files

my_multi_xml = mx.Multi_Xml(['my_output1.xml', 'my_output2.xml'])

xmls = my_multi_xml.get_xml()

# Set plot parameters. Here create legend labeling the calculations for 
# different exponential expansions by first finding the timescale tau and 
# choosing step 150 to compute tau for both calculations.

p_params = []

for xml in xmls:
    props = xml.get_properties_as_floats(['time','rho'])
    tau = -props['time'][150] / math.log(props['rho'][150]/props['rho'][0])
    p_params.append({'label':('{:8.2f}'.format(tau)).strip() + 's'})

# Plot

my_multi_xml.plot_property_vs_property('time','t9', plotParams = p_params,
    legend={'title':'tau'}, savefig='multi_prop_vs_prop.png')

