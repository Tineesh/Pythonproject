class Parent:
    def money(self):
        print("Parent has 10000")

class Son(Parent):
    def bike(self):
        print("Son has a Bike")

class Daughter(Parent):
    def laptop(self):
        print("Daughter has a Laptop")



s = Son()
s.money()
s.bike()

d = Daughter()
d.money()
d.laptop()