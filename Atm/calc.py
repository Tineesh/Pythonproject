from PendingBalance import PendingBalance


class calc:

    def __init__(self):
        self.amount = 0
        self.pending_balance = PendingBalance(10000)

    def amountbalance(self, amount):
        self.amount = amount

        if self.amount < 100:
            print("Amount is less than 100")
        elif self.amount > self.pending_balance.remaining_balance():
            print("Invalid , Amount is greater than the pending balance")
        else:
            print("Withdrawal successful")
