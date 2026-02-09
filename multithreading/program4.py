import time


from threading import Thread


def cube(n):
    print(n*n*n)
def square(n):
    print(n*n)


begin = time.time()
t1=Thread(target=cube,args=(3,))
t2=Thread(target=square,args=(2,))
t1.start()
t2.start()
# t1.join()
# t2.join()
print("time to execute the progarm",time.time()-begin)

def cube(n):
    print(n*n*n)
def square(n):
    print(n*n)

begin = time.time()
cube(3)
cube(2)

print("time to execute the progarm",time.time()-begin)