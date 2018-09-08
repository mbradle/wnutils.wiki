import wnutils.h5 as w5
  
my_h5 = w5.H5('my_output1.h5')

my_h5.plot_group_mass_fractions_vs_property('Step 00125', 't9',
      ['he4', 'c12', 'o16'], use_latex_names=True)

