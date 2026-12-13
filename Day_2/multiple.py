class Father:
    def fathermoney(self):
        return 1000

class mother():
    def mothermoney(self):
        return 500

class son(mother, Father):
    def sonmoney(self):
        money = self.fathermoney() + self.mothermoney()
        return money

obj = son()
print(obj.sonmoney())