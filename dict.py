# dic={"nish":1}

# dic['age']=25

# dic['age']=26


# print(dic)

# # print(dic.keys())

# # print(dic.values())

# # print(dic.items())

# # d1={}
# # for i in range(0,3):
# #     d={input('key') : input() for i in range(0,2)}
# #     d1.update(d)
# # print(d1)




# name="nish"


# # def nme():
# #     global name
# #     name="ayu"
# #     print(name)

# # print(name)
# # nme()
# # print(name)


# # def sum(a,b):
# #     return a+b


# # def print1(a,b):
# #     return sum(a,b)





# # print(print1(9,3))


# def outer(a,b):
#     def inner():
#         return a+b
#     return inner

# r=outer(2,31)
# print(r())


# def apply(func, x):
#     return func(x)

# def add_one(n):
#     return n + 1


# print(apply(add_one, 5))



# import json
# with open("cities.json","r") as f:
#     data=json.load(f)

# print(data)
# print(type(data))
# print(data['pune'])

import time as t
import numpy as np
# li=list(range(10000000))
# s=t.time()
# li=[i**2 for i in li]
# e=t.time()
# print(f"{e-s}")

# s=t.time()

# arr=np.array(li)
# arr=arr**2
# e=t.time()

# print(f"{e-s}")

# arr5 = np.arange(1, 20, 2) # Elements in range(1, 20) 
# print(arr5, arr5.shape)
# print(arr5, arr5.reshape(2,5))


import pandas as pd

s = pd.Series([1,2,3,4],index=['a','b','c','d'])

# print(s)

# print(s.loc['a'])
# print(s.iloc[0])

# s[0]=100
# c=s.drop('a')
# print(s)
# print(c)

# s=c
# print(s)

df=pd.DataFrame([['adam',90],['bob',80]],columns=['name','age'],index=['A','B'])

print(df)

print(df.loc['A':'A','age':])
print(df.iloc[0:,1:])

print(df.at['B','name'])
print(df.iat[1,0])


data = pd.read_csv("data.csv")
print(data)

# print(data.head)
# print(data.tail)
# print(data.sample(2))

print(data[(data["country"]=='USA') &(data["gender"]=="Male")])

print(data.query("`country` == 'USA' and `gender` =='Male'"))
