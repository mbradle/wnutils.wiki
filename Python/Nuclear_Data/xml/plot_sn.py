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

def calc_seps(nucleon, nuclides):
    nm = []
    sep = []
    n = []
    m = []

    m_n = nucleon['n']['mass excess']

    for sp in nuclides:
        m.append(nuclides[sp]['mass excess'])
        n.append(nuclides[sp]['n'])

    for i in range(1, len(m)):
        sep.append(m[i-1] + m_n - m[i]) 

    return (n[1:len(n)], sep)
    

def main():

    # Get arguments

    parser = argparse.ArgumentParser(
        description='Plot the neutron separation energy for a given Z'
    )

    parser._action_groups.pop()

    required = parser.add_argument_group('required arguments')

    optional = parser.add_argument_group('optional arguments')

    required.add_argument('xml_file', metavar='xml_file',
                        help='the input file')

    required.add_argument('Z', metavar='Z',
                          help='the z value')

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
                        default = 'N, Neutron Number', help='x axis label')

    optional.add_argument('--ylabel', metavar='ylabel', type=str,
                        default = '${\\rm S_n\ (MeV)}$', help='y axis label')

    optional.add_argument('--title', metavar='title', type=str,
                        help='plot title')

    optional.add_argument('--output_png', metavar='output_png', type=str,
                        help='output file name')

    args = parser.parse_args()

    xml = wx.Xml(args.xml_file)

    nucleon = xml.get_nuclide_data("[z = 0 and a = 1]")
    nuclides = xml.get_nuclide_data(
        "[z = " + str(args.Z) + "]"
    )

    if not nuclides:
        print('Z = ' + args.Z + ' not present in nuclear data')
        exit()

    result = calc_seps(nucleon, nuclides)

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
