import wnutils.multi_xml as mx
import math

my_multi_xml = mx.Multi_Xml(['my_output1.xml', 'my_output2.xml'])

xmls = my_multi_xml.get_xml()

p_params = []

for xml in xmls:
    props = xml.get_properties_as_floats(['time','rho'])
    tau = -props['time'][150] / math.log(props['rho'][150]/props['rho'][0])
    p_params.append({'label':('{:8.2f}'.format(tau)).strip() + 's'})

my_multi_xml.plot_property_vs_property('time','t9', plotParams = p_params,
    legend={'title':'tau'})

