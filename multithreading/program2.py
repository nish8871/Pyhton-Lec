from threading import Thread,current_thread
from time import sleep


def display(n):
    for i in range(0,n):
        print("hello i am thread \n")
        sleep(1)


t1=Thread(target=display,args=(5,))

t1.start()

print("main thread")
sleep(0.5)
print("main thread")
print("main thread")
print("main thread")
sleep(0.5)
print("main thread")
print("main thread")
