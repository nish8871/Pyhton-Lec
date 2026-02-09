li=[num for num in range(0,6)]

print(li)


l2=[num for num in range(0,10) if num%2==0]

print(l2)


l3=[num if num%2==0 else "oddd" for num in range(0,10)]

print(l3)


l4=[[num for num in range(0,4) if num==0 or num==2] for i in range(0,10)]

print(l4)

#tuple comphension
# t1=tuple(ch for ch in "nishanth")

# print(t1)


#this is not tuple this is genrator exp. 
#A generator expression in Python is a way to create a generator using a short, simple syntax—similar to list comprehension but using parentheses.
#✔ A generator expression creates a generator, which gives one value at a time, instead of creating the whole list in memory.
#

# t2=(ch for ch in "gupta")
# for i in t2:
#     print(i,end=" ")



dic=dict({'name':'nishant','age':12})
dic1=dict({'name':'ayu'})
# print(dic1)
# print(dic)




for i , j in dic.items():
    print(i," ",j)


for keys in dic.keys():
    print(keys)


for val in dic.values():
    print(val)



    ## Tomorrow complete the left over lecrture+left over oops videos+if time left plese complete bst and hash vidoes