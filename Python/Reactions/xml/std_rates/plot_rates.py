# This is an example of how to plot reaction rates.

import numpy as np
import wnutils.xml as wx
import matplotlib
import matplotlib.pyplot as plt

# Set font size

matplotlib.rcParams.update({'font.size': 12})

# Read in input file

my_xml = wx.Xml('my_output1.xml')

# Get the reactions

reactions = my_xml.get_reaction_data()

s1 = 'he4 + si28 -> s32 + gamma'
s2 = 'n + si28 -> si29 + gamma'

if s1 not in reactions or s2 not in reactions:
    print('Reactions not both present')
    exit()
   
r1 = reactions[s1]
r2 = reactions[s2]

# Get temperatures

t9s = np.power(10., np.linspace(-2,1))

# Compute rates

y1 = []
y2 = []

for t9 in t9s:
  y1.append(r1.compute_rate(t9))
  y2.append(r2.compute_rate(t9))

# Plot

plt.plot(t9s, y1, label=r1.get_latex_string())
plt.plot(t9s, y2, label=r2.get_latex_string())

plt.xscale('log')
plt.yscale('log')

plt.xlim([0.01, 10])
plt.ylim([1.e-4, 1.e8])

plt.xlabel('${\\rm T_9}$')
plt.ylabel('${\\rm N_A \\langle \\sigma v \\rangle\ (cm^3\ s^{-1}\ g^{-1})}$')

plt.legend()

plt.savefig('plot_rates.png')
