from abc import ABC, abstractmethod

class ABCclass(ABC):
    def print(self, x):
        print("Passed value: ", x)

    @abstractmethod
    def task(self):
        print("We are inside ABCclass's task method.")
class TestingClass(ABCclass):
    def task(self):
        print("We are inside TestingClass's task method.")
test_obj = TestingClass()
test_obj.task()
test_obj.print(1000)