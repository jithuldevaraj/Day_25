import pandas

data = pandas.read_csv("./2018_Central_Park_Squirrel_Census_-_Squirrel_Data_20260518.csv")
data_2 = pandas.read_csv("./weather_data.csv")

dict_data = {"Primary Fur Color" : ["Gray", "Black", "Cinnamon"],
 "Count" : [len(data[data["Primary Fur Color"] == "Gray"]), len(data[data["Primary Fur Color"] == "Black"]), len(data[data["Primary Fur Color"] == "Cinnamon"])]}

dataF_count = pandas.DataFrame(dict_data)
dataF_count.to_csv("./Final_Count.csv")
