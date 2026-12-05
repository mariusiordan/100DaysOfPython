import pandas

data = pandas.read_csv("weather_data.csv")

# print(data)
# print(type(data))
# print(data["temp"])

# data_dict = data.to_dict()
#
# print(data_dict)
#
# temp_list = data["temp"].to_list()
# print(temp_list)
# days_list = data["day"].to_list()
# print(days_list)
# # for _ in range(len(data.columns)):
# #     print(data.columns[_])
#
# average_temp = sum(temp_list) / len(temp_list)
# print(f"the average temp: {round(average_temp, 2)}")
# print(data["temp"].mean())
# print(data["temp"].max())
#
# print(data.condition)
# print(data.day)
#
# print(data[data.day == "Monday"])

#create data from scratch
data_dict = {
    "students": ["Amy", "James", "Angela"],
    "scores": [76, 56, 65]
}

new_data = pandas.DataFrame(data_dict)
new_data.to_csv("new_data.csv")
print(new_data)

