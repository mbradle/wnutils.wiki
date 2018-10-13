# This is an example of how to plot reaction rates.

import argparse
import numpy as np
import wnutils.xml as wx
import matplotlib
import matplotlib.pyplot as plt

# Get arguments

parser = argparse.ArgumentParser(description='Plot rates vs. t9')

parser.add_argument('xml_file', metavar='xml_file', type=str,
                    help='the input file')

parser.add_argument('reac_xpath', metavar='reac_xpath', type=str,
                    nargs='*', help='xpath for reactions')

parser.add_argument('--font_size', metavar='font_size', type=float,
                    default = 12, help='font size')

parser.add_argument('--xlim_lo', metavar='xlim_lo', type=float,
                    default = 0.01, help='lower limit on the x range')


parser.add_argument('--xlim_hi', metavar='xlim_hi', type=float,
                    default = 10, help='upper limit on the x range')

parser.add_argument('--ylim_lo', metavar='ylim_lo', type=float,
                    default = 1.e-4, help='lower limit on the y range')

parser.add_argument('--ylim_hi', metavar='ylim_hi', type=float,
                    default = 1., help='upper limit on the y range')

parser.add_argument('--xscale', metavar='xscale', type=str,
                    default = 'linear', help='scaling for y axis')

parser.add_argument('--yscale', metavar='yscale', type=str,
                    default = 'linear', help='scaling for y axis')

parser.add_argument('--ylabel', metavar='ylabel', type=str,
                     default = (
                         '${\\rm N_A \\langle \\sigma v \\rangle\
                         (cm^3\ s^{-1}\ mol^{-1})}$'
                     ), help='y axis label'
                   )

parser.add_argument('--legend_loc', metavar='legend_loc', type=str,
                    default='upper left', help='legend location')

parser.add_argument('--output_png', metavar='output_png', type=str,
                    help='output file name')

args = parser.parse_args()

# Set font size

matplotlib.rcParams.update({'font.size': args.font_size})

# Read in input file

my_xml = wx.Xml(args.xml_file)

# Get the reactions

reactions = []

for xp in args.reac_xpath:
    reac = my_xml.get_reaction_data(xp)
    if len(reac) != 1:
        print(xp, ' does not give single reaction.')
        exit()
    for r in reac:
        reactions.append(reac[r])

# Get temperatures

if args.xscale == 'log':
    x1 = np.log10(args.xlim_lo)
    x2 = np.log10(args.xlim_hi)
    t9s = np.power(10., np.linspace(x1,x2, 200))
else:
    t9s = np.linspace(args.xlim_lo, args.xlim_hi, 200)

# Compute rates

y = {}

for reac in reactions:
    yy = []
    for t9 in t9s:
        yy.append(reac.compute_rate(t9)) 
    y[reac.get_string()] = yy

# Plot

for reac in reactions:
    plt.plot(
        t9s, y[reac.get_string()],
        label=reac.get_latex_string()
    )

plt.xscale(args.xscale)
plt.yscale(args.yscale)

plt.xlim([args.xlim_lo, args.xlim_hi])
plt.ylim([args.ylim_lo, args.ylim_hi])

plt.xlabel('${\\rm T_9}$')
plt.ylabel(args.ylabel)

plt.legend()

if args.output_png is not None:
    plt.savefig(args.output_png)
else:
    plt.show()
