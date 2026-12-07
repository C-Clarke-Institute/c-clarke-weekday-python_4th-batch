import threading
import time

counter = 0
lock = threading.Lock()
def increment():
    global counter
    for i in range(10000):
        time.sleep(0.000001)
        with lock:
            counter += 1

#deadlocks

t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)
t1.start()
t2.start()

t1.join()
t2.join()

print(counter)