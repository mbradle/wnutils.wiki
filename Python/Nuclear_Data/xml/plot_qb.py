# Copyright 2018 Clemson University
#
# Author: Bradley S. Meyer
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.

# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.

# To obtain a copy of the GNU General Public License,
# see <https://www.gnu.org/licenses/>.

import wnutils.xml as wx
import matplotlib.pyplot as plt
import argparse

def calc_qbs(nuclides):
    z = []
    m = []
    qb = []

    for sp in nuclides:
        m.append(nuclides[sp]['mass excess'])
        z.append(nuclides[sp]['z'])

    for i in range(len(m)-1):
        qb.append(m[i] - m[i+1]) 

    return (z[0:len(z)-1], qb)
    

def main():

    # Get arguments

    parser = argparse.ArgumentParser(
        description='Plot the Q_beta energy for a given A'
    )

    parser._action_groups.pop()

    required = parser.add_argument_group('required arguments')

    optional = parser.add_argument_group('optional arguments')

    required.add_argument('xml_file', metavar='xml_file',
                        help='the input file')

    required.add_argument('A', metavar='A',
                          help='the a value')

    optional.add_argument('--font_size', metavar='font_size', type=float,
                    default = 12, help='font size')

    optional.add_argument('--xlim', metavar='ylim',
                        type=lambda s: [int(item) for item in s.split(',')],
                        help='lower,upper limits on the y range')

    optional.add_argument('--ylim', metavar='ylim',
                        type=lambda s: [int(item) for item in s.split(',')],
                        help='lower,upper limits on the x range')

    optional.add_argument('--xscale', metavar='xscale', type=str,
                        default = 'linear', help='scaling for y axis')

    optional.add_argument('--yscale', metavar='yscale', type=str,
                        default = 'linear', help='scaling for y axis')

    optional.add_argument('--xlabel', metavar='ylabel', type=str,
                        default = 'Z, Proton Number', help='x axis label')

    optional.add_argument('--ylabel', metavar='ylabel', type=str,
                        default = '${\\rm Q_\\beta\ (MeV)}$',
                        help='y axis label')

    optional.add_argument('--title', metavar='title', type=str,
                        help='plot title')

    optional.add_argument('--output_png', metavar='output_png', type=str,
                        help='output file name')

    args = parser.parse_args()

    xml = wx.Xml(args.xml_file)

    nuclides = xml.get_nuclide_data(
        "[a = " + str(args.A) + "]"
    )

    if not nuclides:
        print('A = ' + args.A + ' not present in nuclear data')
        exit()

    result = calc_qbs(nuclides)

    plt.plot(result[0], result[1])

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

    if args.output_png is not None:
        plt.savefig(args.output_png[0])
    else:
        plt.show()


if __name__ == "__main__":
    main()
