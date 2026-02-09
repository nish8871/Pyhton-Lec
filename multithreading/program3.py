from threading import Thread,current_thread

from time import sleep


# class myThread(Thread):
#     def __init__(self):
#         Thread.__init__(self)
#         print("constructor")
#     def run(self,n):
#         for i in range(0,5):
#             print("thread my 1")


# t1=myThread()

# t1.start()


from threading import Thread,main_thread,enumerate,active_count

class myThread(Thread):
    def __init__(self, n):
        
        super().__init__()
        self.n = n
        print("constructor")

    def run(self):
        for i in range(self.n):
            print("thread my 1\n")

t1 = myThread(5)
t1.start()

print(t1.is_alive())
print(active_count())

for i in range(0,10):
    print("main thread")

print(t1.is_alive())


print(main_thread())

print(enumerate())


print(t1.native_id)

    