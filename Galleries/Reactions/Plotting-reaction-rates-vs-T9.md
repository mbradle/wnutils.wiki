[[/Figures/Reactions/xml/plot_rates.png|alt=plot_rates]]

Create this plot (saved as *my_plot.png*) from the webnucleo XML file [my_output1.xml](https://wnutils.readthedocs.io/en/latest/data_tutorial.html) with the script [plot_rates.py](http://github.com/mbradle/wnutils/wiki/Python/Reactions/xml/std_rates/plot_rates.py) by typing

**python plot_rates.py my_output1.xml "[reactant = 'si28' and reactant = 'n' and product = 'gamma']" "[reactant = 'si28' and reactant = 'he4' and product = 'gamma']" --yscale log --ylim_lo 1 --ylim_hi 1.e7 --xscale log --output_png my_plot.png**

