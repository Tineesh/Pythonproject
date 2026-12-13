class GrandParent:
    def house(self):
        print("Grand Parent's House")


class Parent(GrandParent):    # Multilevel Inheritance
    def car(self):
        print("Parent's Car")


class Uncle(GrandParent):     # Hierarchical Inheritance
    def land(self):
        print("Uncle's Land")


class Child(Parent, Uncle):   # Multiple Inheritance
    def bike(self):
        print("Child's Bike")


obj = Child()

obj.house()
obj.car()
obj.land()
obj.bike()