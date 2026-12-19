import time

def usingWhile():
    i = 0
    while i < 100:
        i += 1
        print(i)

def usingFor():
    for i in range(100):
        print(i)

init = time.time()
usingFor()
t1 = time.time() - init

init = time.time()
usingWhile()
t2 = time.time() - init

print(f"For loop time: {t1:.6f}s")
time.sleep(2)             #It will stop the process for 2 seconds.
print(f"While loop time: {t2:.6f}s")

#Another program for printing current time 
t = time.localtime()
formatted_time = time.strftime("%y-%m-%d %H:%M:%S", t)
print(formatted_time)