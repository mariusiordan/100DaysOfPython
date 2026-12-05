# data =[]
#
# with open("./weather_data.csv") as file:
#     reader = file.read().splitlines()
#     data.append(reader)
#
# print(data)

import csv

with open("weather_data.csv") as data_file:
    data = csv.reader(data_file)
    temperatures = []
    for row in data:
        temp = row[1]
        if row[1] != "temp":
            temperatures.append(int(row[1]))

    print(temperatures)


