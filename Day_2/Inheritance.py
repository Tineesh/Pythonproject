class A:
    def money(self):
        return 1000

class B(A):
    def child_money(self):
        money =self.money()
        return money



obj = B()
print(obj.child_money())