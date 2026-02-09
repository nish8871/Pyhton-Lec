# with open("names1.txt","w") as f:
#     for i in range(0,5):
#         f.write(input()+"\n")
# with open("names1.txt","r") as f:
#     d=f.read()
#     print(d)

# with open("log1.txt","a") as f:
#     f.write("progarm success")
# with open("log1.txt","r") as f:
#     print(f.read())

# li=[5,10,15,20,25]

# l1=[num for num in li if num>=15]
# print(l1)

import json
population={

    'pune':100000,
    'indore':10000,
    'dhar':1000


}

with open("cities.json","w") as f:
   json.dump(population,f)

with open("cities.json","r") as f:
    a=json.load(f)
    print(a)


