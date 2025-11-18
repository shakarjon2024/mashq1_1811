
class BankAccount:
    def __init__(self, balance=0):
        self.__balance = balance   

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        raise NotImplementedError("withdraw() metodi qayta aniqlanishi kerak!")

    def get_balance(self):
        return self.__balance


    def _change_balance(self, amount):
        self.__balance += amount


class SavingsAccount(BankAccount):
    def withdraw(self, amount):
        bonus = amount * 0.02      
        total_deduction = amount - bonus  

        if self.get_balance() >= total_deduction:
            self._change_balance(-total_deduction)
            print(f"SavingsAccount: {amount} so‘m yechildi, {bonus} so‘m bonus qo‘llandi.")
        else:
            print("SavingsAccount: Yetarli mablag‘ yo‘q!")



class CheckingAccount(BankAccount):
    def __init__(self, balance=0, overdraft_limit=500_000):
        super().__init__(balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if self.get_balance() - amount >= -self.overdraft_limit:
            self._change_balance(-amount)
            print(f"CheckingAccount: {amount} so‘m yechildi (overdraft ruxsat).")
        else:
            print("CheckingAccount: Overdraft limiti oshib ketdi!")




accounts = [
    SavingsAccount(1_000_000),
    CheckingAccount(200_000, overdraft_limit=300_000),
    SavingsAccount(500_000),
]


for acc in accounts:
    acc.withdraw(150_000)
    print("Yangi balans:", acc.get_balance())
    print("-" * 30)
