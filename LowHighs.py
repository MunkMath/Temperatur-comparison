import csv
from matplotlib import pyplot as plt
from datetime import datetime



def Temps_lists(x):
    """
    Storage function for high and low temperatures with dates isolated and formatted.
    """

    file = x
    with open(x) as f:
        reader = csv.reader(f)
        header = next(reader)
    
    
        #The try-except enables skipping missing data collections rows from csv-file  
        dates, highs, lows = [], [], []
        for col in reader:
            try:
                date = datetime.strptime(col[0], '%Y-%m-%d')
                high = int(col[1])
                low = int(col[3])
            except ValueError:
                print(date, "Missing data")
            else:
                highs.append(high)
                lows.append(low)
                dates.append(date)

        return {
                "dates" : dates,
                "highs": highs,
                "lows" : lows,
                }



def LowHigh_graph(x):
    """
    High and low temperature graphs for input data. Input x must be used as a string with file-name
    """

    dict = Temps_lists(x)
    highs = dict["highs"]
    lows = dict["lows"]
    dates = dict["dates"]

    #Formatting title names
    Format_prelim = (x.removesuffix("_2014.csv")).title()
    Format_name = Format_prelim.replace("_", " ")

    #Plotting
    #The fill_between, alpha just lowers colour intensity   
    figure = plt.figure(dpi = 128, figsize = (10,7))
    plt.plot(dates, highs, c = 'red', alpha = 0.5)
    plt.plot(dates, lows, c = 'blue', alpha = 0.5)
    plt.fill_between(dates, highs, lows, facecolor='blue', alpha=0.1)
    figure.autofmt_xdate()

    plt.title("Temperatures (F), " + Format_name, fontsize = 24)
    plt.xlabel('', fontsize = 16)
    plt.ylabel("Temperature")
    plt.tick_params(axis='both', which = 'major', labelsize = 16)