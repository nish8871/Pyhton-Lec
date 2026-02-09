info=[

    ("alice","math"),
    ("bob","sci"),
    ("alien","astro"),
    ("mia","prn"),
    ("sunny","math"),
    ("dia","sci")
]

l1=set()
for i in info:
    #if i[1] not in l1:
        l1.add(i[1])


print(l1)

listeng=[]

for i in info:
        if i[1]=='sci':
            listeng.append(i[0])



print(listeng)

d={}
for name,course in info:
    if d.get(course)==None:
        d.update({course:set()})
        d[course].add(name)
    else:
        d[course].add(name)

print(d)

class stu:
     @classmethod
     def display(cls):
          print("pribting display")


# s=stu()

# s.display()

stu.display()

##  d[course].add(name)  -- it is just like c.add()  here we did like dict[course]=set()  just liek c=set()

## so we do .add()  that meqan set name - dict[course].add(name)