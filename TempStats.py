import math
import csv
from great_tables import GT
from LowHighs import *
import pandas as pd


def diffs(x,y):
    """
    Simpe computer for differences of two lists
    """

    differences = []
    for a,b in x,y:
        difference = abs(x-y)
        differences.append(difference)

    return differences





def mean(x):
    """
    Simple mean computer for list inputs.
    """

    return sum(x)/len(x)





def Stats(x,y):

    """
    "Function that imports CSV weather information and yields statistical information in a neat table"
    """

    #Data for first list
    dictx = Temps_lists(x)
    highs_x = dictx["highs"]
    lows_x = dictx["lows"]
    dates_x = dictx["dates"]

    max_highsx = max(highs_x)
    min_highsx = min(highs_x)

    max_lowsx = max(lows_x)
    min_lowsx = min(lows_x) 

    avg_highx = round(mean(highs_x),2)
    avg_lowx = round(mean(lows_x),2)




    #Data for second list
    dicty = Temps_lists(y)
    highs_y = dicty["highs"]
    lows_y = dicty["lows"]
    dates_y = dicty["dates"]

    max_highsy = max(highs_y)
    min_highsy = min(highs_y)

    max_lowsy = max(lows_y)
    min_lowsy = min(lows_y) 

    avg_highy = round(mean(highs_y),2)
    avg_lowy = round(mean(lows_y),2)


    #Labelings
    rx = x.removesuffix("_2014.csv")
    ry = y.removesuffix("_2014.csv")


    #Forming table dictionary and implementing great-tables.
    Table_dict = {
    "Data Type/Place" : ["Max high temp.", "Min high temp.", "Max low temp.", "Min low temp.", "Average highs", "Average lows"],
    rx : [max_highsx, min_highsx, max_lowsx, min_lowsx, avg_highx, avg_lowx],
    ry : [max_highsy, min_highsy, max_lowsy, min_lowsy, avg_highy, avg_lowy],
    }

    frame = pd.DataFrame(Table_dict)

    table = (
        GT(frame)
        .tab_header("Descriptors for temperaturs")
        .cols_align(align = "center", columns = [rx,ry])
        .cols_width({
        rx : "140px",
        ry : "140px",
        })
    )

    table.gtsave("TempStats.png")


Stats('sitka_weather_2014.csv', 'death_valley_2014.csv')