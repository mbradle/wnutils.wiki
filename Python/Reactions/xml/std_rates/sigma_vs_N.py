import argparse
import wnutils.xml as wx
import numpy as np
from astropy import constants as pc
from astropy import units as u
from matplotlib import pyplot as plt

# Get arguments

parser = argparse.ArgumentParser(description='Plot cross sections for a given type of reaction of a given element vs. N')

parser.add_argument('xml_file', metavar='xml_file', type=str,
                    help='the input file')

parser.add_argument('--reac_xpath', metavar='reac_xpath', type=str,
                    default = "[reactant = 'n' and count(reactant) = 2  and product = 'gamma' and count(product) = 2]", 
                    help='xpath for reaction')

parser.add_argument('--t9', metavar='t9', type=float,
                     default = 0.5, help='temperature in billions of Kelvin')

parser.add_argument('--Z', metavar='Z',
                     default = 50, help='the z value')

parser.add_argument('--xscale', metavar='xscale', type=str,
                    default = 'linear', help='scaling for y axis')

parser.add_argument('--yscale', metavar='yscale', type=str,
                    default = 'linear', help='scaling for y axis')

parser.add_argument('--ylabel', metavar='ylabel', type=str,
                     default = (
                         '${\\sigma}$ mb'
                     ), help='y axis label'
                   )

parser.add_argument('--xlabel', metavar='xlabel', type=str,
                     default = 'N, Neutron Number', help='x axis label')

parser.add_argument('--xlim', metavar='xlim',
                        type=lambda s: [int(item) for item in s.split(',')],
                        help='lower,upper limits on the x range')

parser.add_argument('--ylim', metavar='ylim',
                        type=lambda s: [int(item) for item in s.split(',')],
                        help='lower,upper limits on the y range')

parser.add_argument('--title', metavar='title', type=str,
                        help='plot title')

args = parser.parse_args()

# Input xml file
my_xml = wx.Xml(args.xml_file)

# Calculate Temperature for thermal velocity
T = args.t9 * 1.e9 * u.K

sig_dict = {}

# Calculate thermal velocity
v_t = np.sqrt((2 * pc.k_B.decompose(u.cgs.bases) * T) / pc.m_n.decompose(u.cgs.bases))

reac = my_xml.get_reaction_data(args.reac_xpath)

for s in reac:
    reaction = reac[s]
    rate = reaction.compute_rate(args.t9)* u.cm**3 /u.second /u.mol
    sigma = (rate / (pc.N_A * v_t)).to(u.barn)

#convert to millibarns and strip units
    usigma = 1000 * sigma / u.barn

    reactants = reaction.get_reactants()

    for r in reactants:
        if r !='n':
            sig_dict[r] = usigma

y = []
x = []

nuclides = my_xml.get_nuclide_data(
    "[z = " + str(args.Z) + "]"
)

for key in list(nuclides.keys()):
    if key not in sig_dict:
        del nuclides[key]

for key in list(sig_dict.keys()):
    if key not in nuclides:
        del sig_dict[key]

for nuclide in nuclides:
    y.append(sig_dict[nuclide])
    x.append(nuclides[nuclide]['n'])

for k,v in sorted(sig_dict.items()):
    print(str(k)+': ' + str(v))

plt.xscale(args.xscale)
plt.yscale(args.yscale)

if args.xlim is not None:
        if len(args.xlim) != 2:
            print("Invalid x limit argument--should be lower,upper")
            exit()
        plt.xlim(args.xlim)

if args.ylim is not None:
        if len(args.ylim) != 2:
            print("Invalid y limit argument--should be lower,upper")
            exit()
        plt.ylim(args.ylim)

plt.xlabel(args.xlabel)
plt.ylabel(args.ylabel)

if args.title is not None:
        plt.title(args.title)

plt.plot(x, y)
plt.show()
