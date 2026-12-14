from threading import Thread
from time import sleep
class Demo:
    def fun1(self):
        for i in range(5):
            print("Hello from Thread 1")
            sleep(2)   
    def fun2(self,name):
        for i in range(5):
            print("Hello from Thread 2",name)
            sleep(2)
d=Demo()
t1 = Thread(target=d.fun1)
t2 = Thread(target=d.fun2,args=("Saurabh",))
t1.start()
t2.start()