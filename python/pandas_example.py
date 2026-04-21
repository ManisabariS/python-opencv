import pandas as pd
import matplotlib.pyplot as plt
# data = {
#     'name':["mani","raja","sabari","prabu"],
#     'age':[20,14,20,25],
#     'city':["Coimbatore","Erode","Chennai","Coimbatore"]
# }
#
# df = pd.DataFrame(data)
# print(df)
# plt.plot(df['age'],df['city'])
# plt.show()

df = pd.read_csv("student_data_1000.csv")
# print('data.loc[0]:\n',data.loc[0])
# print("_______________________________________________________________________________________________________________________")
# print('data.head():\n',data.head())
# print("_______________________________________________________________________________________________________________________")
#
# print('data.tail():\n',data.tail())
# print("_______________________________________________________________________________________________________________________")
#
# print('data.describe():\n',data.describe())

# df['merged'] = df['Department'] + '-' + df['Year'].astype(str)
# # print(df.head())
# print(df.head())
# df.drop("Year", axis=1, inplace=True)
# df.drop(0, inplace=True)
# # print(df.head())
# result= {
# }
#
#
#
# print(df.groupby("Department")['Year'].count())

data = {
    "temp":[36,32,33,36,39,34],
    "rain":["NO","YES","YES","NO","NO","YES"]
}

df = pd.DataFrame(data, index=['day1','day2','day3','day4','day5','day6'])

print(df.loc['day5'])

