from threading import Thread,current_thread
import threading
def display():
    for i in range(0,10):
        print("helllo this is thread")

t1=Thread(target=display)
t1.start()


for i in range(0,10):
    print("hi main")

print(threading.current_thread())