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

import argparse
import wnutils.xml as wx

def single_rate_fission(in_file):
    rate_data = []
    rate_data.append(in_file.readline().strip())
    return rate_data

def table_entry_fission(in_file, out_file):
    n_entries = int(file.readline())
    for n in range(n_entries):
        out_file.write(file.readline().strip())

def non_smoker_fission(file, data):
    n_fits = int(file.readline())

    if n_fits == 1:
        out_file.write(in_file.readline.strip())
        out_file.write(in_file.readline.strip())
        out_file.write(in_file.readline.strip())
    else:
        for fit in range(n_fits):
            f = etree.SubElement(data, "fit")
            line = file.readline().rstrip()
            if line == "":
                line = file.readline().rstrip()
            f.set('note', line)
            result = read_data(file)
            for r in rd:
                d = etree.SubElement(f, r)
                d.text = result[r]
        
def user_rate(file, data):
    props = etree.SubElement(data, "properties")
    n_props = int(file.readline())
    n_tags = int(file.readline())
    for n in range(n_props):
        line = file.readline()
        words = line.split()
        prop = etree.SubElement(props, "property")
        prop.set("name", words[0])
        s_prop = ""
        if n_tags == 0:
            for n in range(1, len(words)):
                s_prop += " " + words[n]
        elif n_tags == 1:
            prop.set("tag1", words[1])
            for n in range(2, len(words)):
                s_prop += " " + words[n]
        elif n_tags == 2:
            prop.set("tag1", words[1])
            prop.set("tag2", words[2])
            for n in range(3, len(words)):
                s_prop += " " + words[n]
        else:
            print('Invalid number of property tags')
            exit()
        prop.text = s_prop.lstrip(' ')
    file.readline()

def main():
            
    parser = argparse.ArgumentParser(
                description='Convert a reaction text file to XML'
             )

    parser.add_argument('in_xml', metavar='in_xml', help='input nuclear xml')
    parser.add_argument('in_text', metavar='in_text', help='input text file')
    parser.add_argument('out_text', metavar='out_text', help='output text file')

    args = parser.parse_args()

    # Set nuclide hash

    xml = wx.Xml(args.in_xml)

    nuclides = {}

    nd = xml.get_nuclide_data()

    for sp in nd:
        nuclides[(str(nd[sp]['z']), str(nd[sp]['a']))] = sp

    # Read in reaction data

    out_file = open(args.out_text, "w")

    with open(args.in_text) as in_file:
        reaction_type = in_file.readline().rstrip()

        if reaction_type == 'user_supplied_fit':
            key = file.readline().rstrip()
      
        source = in_file.readline().rstrip()

        n_reactants = int(in_file.readline().strip())

        reactants = []

        zr = 0
        ar = 0

        for n in range(n_reactants):
            line = in_file.readline()
            words = line.split()
            nuclide = (words[0], words[1])
            zr += int(words[0])
            ar += int(words[1])
            if nuclide in nuclides:
                reactants.append(nuclides[nuclide])
            else:
                print(nuclide + ' not present')
                exit()
           
        if reaction_type == 'single_rate':
            rate_data = single_rate_fission(in_file)
        elif reaction_type == 'rate_table':
            rate_data = table_entry_fission(in_file, out_file)
#        elif reaction_type == 'non_smoker_fit':
#            non_smoker_fission(in_file, out_file)
#        elif reaction_type == 'user_supplied_fit':
#            user_rate_fission(in_file, out_file)

        while True:
            line = in_file.readline().strip()
            if line:
                words = line.split()
                products = []
                zp = 0
                ap = 0
                for i in range(0, len(words) - 1, 2):
                    nuclide = (words[i], words[i+1]) 
                    zp += int(words[i])
                    ap += int(words[i+1])
                    if nuclide in nuclides:
                        products.append(nuclides[nuclide])
                    else:
                        print(nuclide + ' not present')         
                        exit()
                residual = (str(zr - zp), str(ar - ap))
                if residual in nuclides:
                    products.append(nuclides[residual])
                else:
                    print(residual + ' not present' )
                    exit()
                factor = float(words[len(words)-1])
                out_file.write(reaction_type + '\n')
                out_file.write(source + '\n')
                out_file.write(str(len(reactants)) + '\n')
                for reactant in reactants:
                    out_file.write(reactant + '\n')
                out_file.write(str(len(products)) + '\n')
                for product in products:
                    out_file.write(product + '\n')
                for line in rate_data:
                    out_file.write(line + '\n')
                out_file.write('\n')
            else:
                break


if __name__ == "__main__":
    main()
