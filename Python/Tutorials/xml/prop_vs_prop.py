import wnutils.xml as wx

my_xml = wx.Xml('my_output1.xml')
kw = {'xlabel':'time (s)', 'ylabel':'$T_9$'}
kws = {'savefig':('prop_vs_prop.png', {'bbox_inches':'tight'})}
my_params = {'lines.linewidth': 2, 'font.size': 14}
my_xml.plot_property_vs_property('time', 't9', rcParams=my_params, **kw, **kws)
