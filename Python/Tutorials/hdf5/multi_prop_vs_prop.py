import wnutils.multi_h5 as m5

my_multi_h5 = m5.Multi_H5(['my_output1.h5','my_output2.h5'])

zone = ('0','0','0')

my_multi_h5.plot_zone_property_vs_property(zone, 'time',
            ('exposure', 'n'))

