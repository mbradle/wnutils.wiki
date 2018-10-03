import matplotlib
matplotlib.use('Agg')
import sys
import matplotlib.pyplot as plt
import numpy as np
import wnutils.xml as wx
import two_d_weak_rates as td

def plot_vs_t9(r, rhoe):

    t9s = np.power(10., np.linspace(-2,1))

    y = []

    for t9 in t9s:
        y.append(td.compute_2d_weak_rate(r, t9, rhoe))

    plt.plot(t9s,y)
    plt.xlabel('${\\rm T_9}$')
    plt.xlim([t9s[0], t9s[len(t9s)-1]])
    subtitle_str = '${\\rm \\rho Y_e (g/cc) =}$' + "{:.2e}".format(rhoe)
    return (subtitle_str, 'plot_weak_rate_vs_t9.png')

def plot_vs_rhoe(r, t9):

    rhoes = np.power(10., np.linspace(2,10))

    y = []

    for rhoe in rhoes:
        y.append(td.compute_2d_weak_rate(r, t9, rhoe))

    plt.plot(rhoes,y)
    plt.xscale('log')
    plt.xlabel('${\\rm \\rho Y_e\ (g/cc)}$')
    plt.xlim([rhoes[0], rhoes[len(rhoes)-1]])
    subtitle_str = '${\\rm T_9} =$' + str(t9)
    return (subtitle_str, 'plot_weak_rate_vs_rhoe.png')

if len(sys.argv) != 4:
    print('Usage', sys.argv[0], 'xml_file reaction rhoe')
    print('  xml_file = reaction xml file')
    print('  reaction = reaction to plot')
    print('  kw = key,value pair to plot against fixed t9 or rhoe')
    exit()

xml = wx.Xml(sys.argv[1])

reactions = xml.get_reaction_data()

if sys.argv[2] not in reactions:
    print(sys.argv[2] + ' not in reactions collection')
    exit()

r = reactions[sys.argv[2]]

k = sys.argv[3].split("=")[0]
v = sys.argv[3].split("=")[1]

if k == 'rhoe':
    subtitle_str, file_str = plot_vs_t9(r, float(v))
elif k == 't9':
    subtitle_str, file_str = plot_vs_rhoe(r, float(v))
else:
    print('Invalid keyword argument')
    exit()

plt.ylabel('${\\rm Rate\ (s^{-1})}$')

plt.title(r.get_latex_string() + '\n' + subtitle_str)

plt.savefig(file_str)
