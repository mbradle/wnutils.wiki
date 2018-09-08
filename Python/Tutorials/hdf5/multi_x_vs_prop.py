import wnutils.multi_h5 as m5
  
my_multi_h5 = m5.Multi_H5(['my_output1.h5','my_output2.h5'])

zone = ('0','0','0')

p_params = [{'label':'$10^7\ s$', 'color':'black', 'linestyle':'-'}, 
           {'label':'$10^9\ s$', 'color':'black', 'linestyle':':'}]

my_multi_h5.plot_zone_mass_fraction_vs_property(zone, 'time', 'fe56',
            plotParams = p_params, legend={'title':'$\\tau_{mix}$'})
