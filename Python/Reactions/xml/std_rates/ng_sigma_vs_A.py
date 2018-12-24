import wnutils.xml as wx
import numpy as np
from astropy import constants as pc
from astropy import units as u
from matplotlib import pyplot as plt

my_xml = wx.Xml('my_output1.xml')

t9 = 0.8

T = t9 * 1.e9 * u.K

sig_dict = {}

v_t = np.sqrt((2 * pc.k_B.decompose(u.cgs.bases) * T) / pc.m_n.decompose(u.cgs.bases))

reac = my_xml.get_reaction_data("[reactant = 'n' and count(reactant) = 2  and product = 'gamma' and count(product) = 2]")


for s in reac:
    reaction = reac[s]
    rate = reaction.compute_rate(t9)* u.cm**3 /u.second /u.mol
    sigma = (rate / (pc.N_A * v_t)).to(u.barn)

#convert to millibarns and strip units
    usigma = 1000 * sigma / u.barn

    reactants = reaction.get_reactants()
    for r in reactants:
        if r !='n':
            sig_dict[r] = usigma     # reac_dict[r] = reaction

y = []
x = []

nuclides = my_xml.get_nuclide_data(nuc_xpath='[z = 50]')

for key in list(nuclides.keys()):
    if key not in sig_dict:
        del nuclides[key]

for nuclide in nuclides:
    y.append(sig_dict[nuclide])
    x.append(nuclides[nuclide]['a'])

print(y, x)
plt.plot(x, y)
plt.show()
