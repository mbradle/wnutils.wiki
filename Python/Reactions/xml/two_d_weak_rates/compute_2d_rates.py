import sys
import matplotlib
matplotlib.use('Agg')
import wnutils.xml as wx
import two_d_weak_rates as td

if len(sys.argv) < 4 or len(sys.argv) > 5:
    print('Usage: ' + sys.argv[0] + 'xml_file t9 rhoe xpath')
    print('   xml_file = xml file name')
    print('   t9 = T (in 10^9 K)')
    print('   rhoe = rho * Ye (g/cc)')
    print('   xpath = XPath expression to select reactions')
    exit() 
        
xml = wx.Xml(sys.argv[1])

t9p = float(sys.argv[2])
rhoe = float(sys.argv[3])

bind = lambda r, t9: td.compute_2d_weak_rate(r, t9, rhoe)

if len(sys.argv) == 5:
    xpath = sys.argv[4]
else:
    xpath = ''
reacs = xml.get_reaction_data(xpath)

my_funcs = {'two-d weak rates': bind}

for r in reacs:
    print(r, ': ', reacs[r].compute_rate(t9p, user_funcs=my_funcs))

