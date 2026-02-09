## assignment 5 q1

# with open("names.txt","w") as f:
#     for i in range(5):
#         data=f.write(input()+"\n")

    
# with open("names.txt","r") as f:
#     data=f.read()
#     print(data)


##q2

# with open("log.txt","a") as f:
#     f.write("log success")

# with open("log.txt","r") as f:
#     data=f.read()

#     print(data)

#q3

# l=[num for num in range(5,26) if num >=15 and num %5==0]

# print(l)


#q4

# city={
#     'pune':1000,
#     'dhar':100,
#     'seoni':10


# }

# with open("cities.json","w") as f:
#     for i,j in city:
#         f.write(i,j)


# with open("cities.json","r") as f:
#     a=f.read()
#     print(a)

# import json

# json.load("cities.json")



try:

    with open("log.txt","r") as f:
        r=f.read()
        print(r)
except FileNotFoundError:
    print("no file found")
finally:
    print("end of file")
