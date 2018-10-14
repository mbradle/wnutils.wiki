[[/Figures/Reactions/xml/compare_2d_weak_rates_vs_rhoe.png|alt=compare_2d_weak_rates_vs_rhoe]]

Create this plot (saved as *my_plot.png*) from the Fuller, Fowler, Newman XML file [ffn.xml](https://github.com/mbradle/wnutils/wiki/Python/Reactions/xml/data/ffn.xml) and the Langanke and Martinez-Pinedo XML file [lmp.xml](https://github.com/mbradle/wnutils/wiki/Python/Reactions/xml/data/lmp.xml) with the scripts [compare_2d_weak_rates.py](http://github.com/mbradle/wnutils/wiki/Python/Reactions/xml/two_d_weak_rates/compare_2d_weak_rates.py) and
[two_d_weak_rates.py](http://github.com/mbradle/wnutils/wiki/Python/Reactions/xml/two_d_weak_rates/two_d_weak_rates.py) by typing

**python compare_2d_weak_rates.py ffn.xml lmp.xml "[reactant = 'fe56' and reactant = 'electron']" --t9 5 --yscale log --ylim_lo 1.e7 --ylim_hi 1000 --xscale log --xlim_lo 100 --xlim_hi 1.e10 --legend_items "Fuller, Fowler, and Newman" "Langanke and Martinez-Pinedo" --output_png my_plot.png**
