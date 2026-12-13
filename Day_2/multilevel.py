class Father:
    def fathermoney(self):
        return 1000

class mother(Father):
    def mothermoney(self):
        money = self.fathermoney() 
        return money

class son(mother, Father):
    def sonmoney(self):
        money =self.mothermoney()
        return money

obj = son()
print(obj.sonmoney())