import argparse
import matplotlib.pyplot as plt
import numpy as np
import wnutils.xml as wx
import two_d_weak_rates as td

def plot_vs_t9(r, rhoe, label_str):

    t9s = np.power(10., np.linspace(-2,1))

    y = []

    for t9 in t9s:
        y.append(td.compute_2d_weak_rate(r, t9, rhoe))

    plt.plot(t9s,y, label=label_str)
    plt.xlabel('${\\rm T_9}$')

def plot_vs_rhoe(r, t9, label_str):

    rhoes = np.power(10., np.linspace(0,10))

    y = []

    for rhoe in rhoes:
        y.append(td.compute_2d_weak_rate(r, t9, rhoe))

    plt.plot(rhoes, y, label=label_str)
    plt.xlabel('${\\rm \\rho Y_e\ (g/cc)}$')

parser = argparse.ArgumentParser(description='Plot weak rate vs. params')

parser.add_argument('xml_file', metavar='xml_file', type=str, nargs=1,
                    help='the input file')

parser.add_argument('reac_xpath', metavar='reac_xpath', type=str, nargs=1,
                    help='xpath for reaction')

group = parser.add_mutually_exclusive_group()

group.add_argument('--t9', metavar='t9', type=float, nargs='*',
                    default = None, help='a set of temperatures')

group.add_argument('--rhoe', metavar='rhoe', type=float, nargs='*',
                    default = None, help='a set of rhoe values')

parser.add_argument('--xlim_lo', metavar='xlim_lo', type=float,
                    default = 0, help='lower limit on the x range')

parser.add_argument('--xlim_hi', metavar='xlim_hi', type=float,
                    default = 10., help='upper limit on the x range')

parser.add_argument('--ylim_lo', metavar='ylim_lo', type=float,
                    default = 1.e-4, help='lower limit on the y range')

parser.add_argument('--ylim_hi', metavar='ylim_hi', type=float,
                    default = 1., help='upper limit on the y range')

parser.add_argument('--xscale', metavar='xscale', type=str,
                    default = 'linear', help='scaling for y axis')

parser.add_argument('--yscale', metavar='yscale', type=str,
                    default = 'linear', help='scaling for y axis')

parser.add_argument('--legend_loc', metavar='legend_loc', type=str,
                    default='upper left', help='legend location')

parser.add_argument('--output_png', metavar='output_png', nargs='*', type=str,
                    help='output file name')

args = parser.parse_args()

xml = wx.Xml(args.xml_file[0])

reactions = xml.get_reaction_data(args.reac_xpath[0])

if len(reactions) != 1:
    print('XPath', args.reac_xpath[0], 'does not select single reaction.')
    exit()

for r in reactions:
    reac = reactions[r]

if args.t9 is None and args.rhoe is None:
    print("Must define either t9 or rhoe")
    exit()

if args.rhoe:
    legend_title = '${\\rm \\rho Y_e (g/cc)}$'
    for x in args.rhoe:
        x_str = "{:.2e}".format(x)
        plot_vs_t9(reac, float(x), x_str)
elif args.t9:
    legend_title = '${\\rm T_9}$'
    for x in args.t9:
        plot_vs_rhoe(reac, float(x), str(x))

plt.ylabel('${\\rm Rate\ (s^{-1})}$')

plt.xlim([args.xlim_lo, args.xlim_hi])

plt.xscale(args.xscale)

plt.ylim([args.ylim_lo, args.ylim_hi])

plt.yscale(args.yscale)

plt.legend(title = legend_title, loc=args.legend_loc)

plt.title(reac.get_latex_string())

if args.output_png is not None:
    plt.savefig(args.output_png[0])
else:
    plt.show()
