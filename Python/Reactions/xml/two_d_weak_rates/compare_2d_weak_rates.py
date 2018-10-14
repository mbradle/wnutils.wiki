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

parser = argparse.ArgumentParser(description='Plot weak rate in files')

parser.add_argument('xml_files', metavar='xml_files', type=str, nargs=2,
                    help='the input files')

parser.add_argument('reac_xpath', metavar='reac_xpath', type=str,
                    help='xpath for reaction')

group = parser.add_mutually_exclusive_group()

group.add_argument('--t9', metavar='t9', type=float,
                    default = None, help='a temperatures')

group.add_argument('--rhoe', metavar='rhoe', type=float,
                    default = None, help='a rhoe value')

parser.add_argument('--legend_items', metavar='legend_items', type=str, nargs=2,
                    help='legend items labels')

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

parser.add_argument('--title', metavar='title', type=str,
                    help='plot title (default is reaction string)')

parser.add_argument('--sub_title', metavar='title', type=str,
                    help='plot sub title (default is parameter string)')

parser.add_argument('--output_png', metavar='output_png', nargs='*', type=str,
                    help='output file name')

args = parser.parse_args()

xmls = []

for file in args.xml_files:
    xmls.append(wx.Xml(file))

reactions = []

for xml in xmls:
    reac = xml.get_reaction_data(args.reac_xpath)
    if len(reac) != 1:
        print('XPath', args.reac_xpath, 'does not select single reaction.')
        exit()
    for r in reac:
        reactions.append(reac[r])


if args.t9 is None and args.rhoe is None:
    print("Must define either t9 or rhoe")
    exit()

legend_items = []

if args.legend_items is not None:
    for item in args.legend_items:
        legend_items.append(item)
else:
    for file in xml_files:
        legend_items.append(file)
    
if args.rhoe:
    s_title = '${\\rm \\rho Y_e (g/cc) = }$' + '{:.2e}'.format(args.rhoe)
    for i in range(len(reactions)):
        plot_vs_t9(reactions[i], args.rhoe, legend_items[i])
elif args.t9:
    s_title = '${\\rm T_9 = }$' + '{:.2f}'.format(args.t9)
    for i in range(len(reactions)):
        plot_vs_rhoe(reactions[i], args.t9, legend_items[i])

plt.ylabel('${\\rm Rate\ (s^{-1})}$')

plt.xlim([args.xlim_lo, args.xlim_hi])

plt.xscale(args.xscale)

plt.ylim([args.ylim_lo, args.ylim_hi])

plt.yscale(args.yscale)

if args.title is not None:
    title = args.title
else:
    title = reactions[0].get_latex_string()

if args.sub_title is not None:
    sub_title = args.sub_title
else:
    sub_title = s_title

plt.legend(loc=args.legend_loc)

if title != "":
    if sub_title != "":
        plt.title(title + '\n' + sub_title)
    else:
        plt.title(title)

if args.output_png is not None:
    plt.savefig(args.output_png[0])
else:
    plt.show()
