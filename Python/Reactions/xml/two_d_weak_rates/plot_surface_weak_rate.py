import matplotlib
matplotlib.use('Agg')
import sys
from mpl_toolkits.mplot3d import axes3d
import matplotlib.pyplot as plt
import numpy as np
import wnutils.xml as wx
import two_d_weak_rates as td

if len(sys.argv) != 3:
    print('Usage: ' + sys.argv[0] + ' xml_file reaction')
    print('    xml_file = xml file with reactions')
    print('    reaction = reaction to plot')
    exit()

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

xml = wx.Xml(sys.argv[1])

reactions = xml.get_reaction_data()

if sys.argv[2] not in reactions:
    print(sys.argv[2] + ' not in reactions collection')
    exit()

r = reactions[sys.argv[2]]

t9, log10_rhoe, log10_rate = td.set_arrays(r)

x, y = np.meshgrid(log10_rhoe, t9)

ax.plot_surface(x, y, np.power(10., log10_rate))

ax.set_xlabel('${\\rm log_{10} \\rho Y_e}$')
ax.set_ylabel('${\\rm T_9}$')
ax.set_zlabel('${\\rm Rate\ (s^{-1})}$')

plt.title(r.get_latex_string())

plt.savefig('my_plot.png')
