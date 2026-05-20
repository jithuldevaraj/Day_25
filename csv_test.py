import csv

with open("./weather_data.csv") as file_object:  # <_io.TextIOWrapper name='./weather_data.csv' mode='r' encoding='cp1252'>
    csv_data = csv.reader(file_object)  # csv_data : <_csv.reader object at 0x000002E25B1A5460>
    for row in csv_data:  # row : ['day', 'temp', 'condition'], [..]..
        print(row)  # ['day', 'temp', 'condition']
                    # ['Monday', '12', 'Sunny']
                    # ['Tuesday', '14', 'Rain']

#_____________________________________________________________________________________________________________________#

import csv

with open("./weather_data.csv") as file_object:  # <_io.TextIOWrapper name='./weather_data.csv' mode='r' encoding='cp1252'>
    csv_data = csv.reader(file_object)  # csv_data : <_csv.reader object at 0x000002E25B1A5460>
    temperature =[]
    for row in csv_data:  # row : ['day', 'temp', 'condition'], [..]..
        if row[1] != "temp":
            temperature.append(int(row[1]))
    print(temperature)  # [12, 14, 15, 14, 21, 22, 24]


#_____________________________________________________________________________________________________________________#

import pandas

just_data =pandas.DataFrame(
    {"key_1":["value_1", "value_2", "value_3"],
     "key_2":["value_4", "value_5", "value_6"],
     "key_3":["value_7", "value_8", "value_9"]
    }
)

print(just_data)
#      key_1    key_2    key_3
# 0  value_1  value_4  value_7
# 1  value_2  value_5  value_8
# 2  value_3  value_6  value_9