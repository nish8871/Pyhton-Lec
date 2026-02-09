print("heeloo word")


import threading


print(threading.current_thread())

print(threading.current_thread().name)
print(threading.current_thread().ident)

print(threading.current_thread().is_alive())

print(threading.current_thread().isDaemon())

