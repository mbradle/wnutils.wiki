import wnutils.h5 as w5

my_h5 = w5.H5('my_output1.h5')

zone = ('2','0','0')

kws = {'xlabel': 'time (yr)', 'ylabel': '$T_9$'}

my_h5.plot_zone_property_vs_property(zone, 'time', 't9', xfactor=3.15e7, **kws)

