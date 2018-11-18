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

def calc_yh(y):
    yh = []
    for i in range(y.shape[0]):
        yht = 0
        for j in range(y.shape[1]):
            if j > 2:
                yht += y[i,j,:].sum()
        yh.append(yht)
    return yh

def main():

    # Get arguments

    parser = argparse.ArgumentParser(description='Plot Yh vs. property')

    parser._action_groups.pop()

    required = parser.add_argument_group('required arguments')

    optional = parser.add_argument_group('optional arguments')

    parser.add_argument('property', metavar='property',
                        default = 'time', help='the property')

    required.add_argument('xml_files', metavar='xml_files', nargs='+',
                        default = [], help='the input file(s)')

    required.add_argument('--legend_items', metavar='legend_items', nargs='+',
                        default = [], help='legend items')

    optional.add_argument('--font_size', metavar='font_size', type=float,
                    default = 12, help='font size')

    optional.add_argument('--xlim_lo', metavar='xlim_lo', type=float,
                        default = 1.e-4, help='lower limit on the x range')

    optional.add_argument('--xlim_hi', metavar='xlim_hi', type=float,
                        default = 1.e5, help='upper limit on the x range')

    optional.add_argument('--ylim_lo', metavar='ylim_lo', type=float,
                        default = 0, help='lower limit on the y range')

    optional.add_argument('--ylim_hi', metavar='ylim_hi', type=float,
                        default = 1., help='upper limit on the y range')

    optional.add_argument('--xscale', metavar='xscale', type=str,
                        default = 'log', help='scaling for y axis')

    optional.add_argument('--yscale', metavar='yscale', type=str,
                        default = 'linear', help='scaling for y axis')

    optional.add_argument('--xlabel', metavar='ylabel', type=str,
                        default = 'time (s)', help='x axis label')

    optional.add_argument('--ylabel', metavar='ylabel', type=str,
                        default = '${\\rm Y_h}$', help='y axis label')

    optional.add_argument('--legend_loc', metavar='legend_loc', type=str,
                        default='upper left', help='legend location')

    optional.add_argument('--output_png', metavar='output_png', type=str,
                        help='output file name')

    args = parser.parse_args()

    labels = args.legend_items

    xmls = []

    for file in args.xml_files:
        xmls.append(wx.Xml(file))

    if labels is not None:
        if len(labels) != len(xmls):
            print("Number of labels does not agree with number of files.")
            exit()

    for i in range(len(xmls)):
        y = xmls[i].get_all_abundances_in_zones()
        props = xmls[i].get_properties_as_floats([args.property])
        yh = calc_yh(y)
        if i < len(labels):
            plt.plot(props[args.property], yh, label=labels[i])
        else:
            plt.plot(props[args.property], yh)

    plt.xscale(args.xscale)
    plt.yscale(args.yscale)

    plt.xlim([args.xlim_lo, args.xlim_hi])
    plt.ylim([args.ylim_lo, args.ylim_hi])

    plt.xlabel(args.xlabel)
    plt.ylabel(args.ylabel)

    plt.legend(loc=args.legend_loc)

    if args.output_png is not None:
        plt.savefig(args.output_png[0])
    else:
        plt.show()


if __name__ == "__main__":
    main()
