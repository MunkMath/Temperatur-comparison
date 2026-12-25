"""
Comparison between Sitka, Alaska, and Death Valley, California, 2014.
"""

from TempStats import *
from LowHighs import *
import numpy as np
from matplotlib import pyplot as plt

#Data and graph conversion
s = 'sitka_2014.csv'
d = 'death_valley_2014.csv'
first = LowHigh_graph(s)
second = LowHigh_graph(d)

#Double plotting for comparison
plt.show()


Stats('sitka_2014.csv', 'death_valley_2014.csv')