"""
Comparison between Sitka, Alaska, and Death Valley, California, 2014.
"""

from TempStats import *
from LowHighs import *

s = 'sitka_2014.csv'
d = 'death_valley_2014.csv'

LowHigh_graph(s)
LowHigh_graph(d)
Stats('sitka_weather_2014.csv', 'death_valley_2014.csv')