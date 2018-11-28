[[/Figures/Reactions/xml/plot_2d_weak_rates_vs_rhoe.png|alt=plot_2d_weak_rates_vs_rhoe]]

Create this plot from the Fuller, Fowler, Newman XML file [ffn.xml](https://github.com/mbradle/wnutils/wiki/Python/Reactions/xml/data/ffn.xml) with the scripts [plot_2d_weak_rates.py](http://github.com/mbradle/wnutils/wiki/Python/Reactions/xml/two_d_weak_rates/plot_2d_weak_rates.py) and
[two_d_weak_rates.py](http://github.com/mbradle/wnutils/wiki/Python/Reactions/xml/two_d_weak_rates/two_d_weak_rates.py) by typing

**python plot_2d_weak_rates.py ffn.xml "[reactant = 'v50' and reactant = 'electron']" --t9 0.1 1 2 5 10 --yscale log --ylim_lo 1.e-6 --ylim_hi 100 --xscale log --xlim_lo 1.e2 --xlim_hi 1.e10 --output_png my_plot.png**

