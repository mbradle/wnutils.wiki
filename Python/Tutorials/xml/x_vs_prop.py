# To execute, type:
#
# python x_vs_prop.py bw
#
# or
#
# python x_vs_prop.py color
#
# This example collects keyword arguments and parameters into dictionaries and
# merges them.  Keyword arguments can be entered individually in the plot
# method.

import sys
import wnutils.xml as wx

# Check input

if len(sys.argv) != 2:
    print('Usage: ', sys.argv[0], ' flag\n')
    print('  flag = \'color\' or \'bw\'')
    exit()

# Read input into object

my_xml = wx.Xml('my_output1.xml')

# Set plot methods

kw1 = {'xlabel':'time (s)', 'ylabel':r"${\rm T_9}$"}
kw2 = {'xlim':[1.e-5,1], 'xscale': 'log', 'ylim': [0,0.6]}
kw3 = {'use_latex_names': True}

# Set plot parameters and output based on color flag

if sys.argv[1] == 'bw':
    p_params = [{'color':'black'}, {'color':'black', 'linestyle': '--'}]
    kw4 = {'savefig':('x_vs_prop_bw.png', {'bbox_inches':'tight'})}
elif sys.argv[1] == 'color':
    p_params = [ {'color':'red'}, {'color':'blue'}]
    kw4 = {'savefig':('x_vs_prop_color.png', {'bbox_inches':'tight'})}
else:
    print('Invalid color flag')
    exit()

# Set rc parameters

rc1 = {'lines.linewidth': 2, 'font.size': 14}
rc2 = {'text.usetex': True, 'font.family': 'serif'}

# Merge the dictionaries
# Note that for python 3, you can instead do:
# kws = {**kw1, **kw2, **kw3, **kw4}
# my_params = {**rc1, **rc2}

kws = kw1.copy()
kws.update(kw2)
kws.update(kw3)
kws.update(kw4)

my_params = rc1.copy()
my_params.update(rc2)

# Set species

my_species = ['he4', 'fe58']

# Plot

my_xml.plot_mass_fractions_vs_property(
  'time', my_species, rcParams=my_params, plotParams = p_params, **kws
)
