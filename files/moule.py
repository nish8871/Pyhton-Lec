from collections import namedtuple


employee=namedtuple('employee',['name','desgination'])

e1=employee('nish','ase')
e2=employee('dhruv','pet')

print(e1.name)
print(e1)
print(e2.desgination)
print(e2)


from collections import deque

li=[1,2,3,4,5,6,6]

d=deque(li)

d.append(100)
d.appendleft(10)
d.pop()
d.popleft()
print(d)


from collections import Counter

d1=[1,1,1,2,2,3,4,4,4,5,5]

c1=Counter(d1)

print(c1)

print(c1.most_common())
print(c1.keys())

from collections import ChainMap

d1={1:'one',2:'two'}
d2={2:'Two',3:'three'}

cm=ChainMap(d1,d2)

print(cm)

print(cm.get(2))

cm[2]="twoo"

print(d1)
print(d2)

print(cm)


from collections import defaultdict

def1=defaultdict(int,d1)


print(def1)
print(def1[2])
print(def1[3])


from collections import OrderedDict

d={1:'one',2:'two',3:'threee'}

od= OrderedDict(d)

print(d)

print(od)



from collections import UserDict,UserList,UserString
