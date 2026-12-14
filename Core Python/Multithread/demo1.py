from time import sleep
from threading import Thread

class Demo1(Thread):
    def run(self):
        for i in range(5):
            print("wadapav 🥚🥚🥚")
            sleep(1)
class Demo2(Thread):
    def run(self):
        for i in range(5):
            print("Pizza 🍕🍕🍕")
            sleep(1)

t1 = Demo1()
t2 = Demo2()

# t1.run()
# t2.run()

t1.start()   # here start() call run internally and run() method is executed in a separate thread
t2.start()

t1.join()
t2.join()
print("Main thread completed")
print("We will run after 5 seconds completion of both threads")

#in this code we have created two threads and started them using start() method. The run() method is overridden in both classes to define the
# behavior of each thread. The join() method is used to wait for both threads to complete before the main program continues.