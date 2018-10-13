[[/Figures/Reactions/xml/plot_two_d_weak_rate_vs_t9.png|alt=plot_two_dweak_rate_vs_t9]]

Create this plot (saved as *my_plot.png*) from the Fuller, Fowler, Newman XML file [ffn.xml](https://github.com/mbradle/wnutils/wiki/Python/Reactions/xml/data/ffn.xml) with the scripts [plot_2d_weak_rates.py](http://github.com/mbradle/wnutils/wiki/Python/Reactions/xml/two_d_weak_rates/plot_2d_weak_rates.py) and
[two_d_weak_rates.py](http://github.com/mbradle/wnutils/wiki/Python/Reactions/xml/two_d_weak_rates/two_d_weak_rates.py) by typing

**python plot_2d_weak_rates.py ffn.xml "[reactant = 'fe56' and reactant = 'electron']" --rhoe 1.e9 2.e9 3.e9 5.e9 --yscale log --ylim_lo 0.1 --ylim_hi 100 --xscale log --xlim_lo 0.1 --xlim_hi 10 --output_png my_plot.png**

