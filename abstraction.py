from abc import ABC, abstractmethod

class ABsclass(ABC):
    # funtion to print a value
    def print(self,x):
        print("passed value:",x)
    @abstractmethod
    def task(self):
        print("we are inside abstractmethod")
class test(ABsclass):
    def task(self):
        print("we are in inside the test class")
test_obj = test()
test_obj.task
test_obj.print(100)