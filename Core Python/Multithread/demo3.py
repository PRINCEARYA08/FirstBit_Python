from threading import Thread

class Bank:
    balance = 1000
    def withdraw(self, amount):
        if Bank.balance >= amount:
            print(f"Processing withdrawal of {amount}")
            old_balance = Bank.balance
            Bank.balance = old_balance - amount
            print(f"Withdrawal of {amount} successful")
        else:
            print(f"Insufficient balance for {amount}")

b = Bank()
t2 = Thread(target=b.withdraw, args=(700,))
t1 = Thread(target=b.withdraw, args=(500,))
t1.start()
t2.start()
t1.join()
t2.join()
print("Final balance:", Bank.balance)