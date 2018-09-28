from mpl_toolkits.mplot3d import axes3d
import matplotlib.pyplot as plt
import numpy as np
import wnutils.xml as wx
import two_d_weak_rates as td

str = 'fe56 + electron -> mn56 + neutrino_e'

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

xml = wx.Xml('../data/ffn.xml')

reactions = xml.get_reaction_data()

r = reactions[str]

t9, log10_rhoe, log10_rate = td.set_arrays(r)

x, y = np.meshgrid(log10_rhoe, t9)

ax.plot_wireframe(x, y, np.power(10., log10_rate))

ax.set_zlim([1.e-5,1.e6])
ax.set_zscale('log')

plt.savefig('my_plot.png')
