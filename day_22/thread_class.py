import time
from threading import Thread


class ExecutorThread(Thread):
    def __init__(self, task_name : str, duration: int):
        super().__init__()
        self.task_name = task_name
        self.duration = duration

    def run(self):
        print(f"{self.task_name} is starting")
        time.sleep(self.duration)
        print(f"{self.task_name} is finished")


task1 = ExecutorThread("task 1", 20)
task2 = ExecutorThread("task 2", duration=10)

task1.start()
task2.start()

def main():
 fun1()

def fun1():
    fun2()

def fun2():
    pass