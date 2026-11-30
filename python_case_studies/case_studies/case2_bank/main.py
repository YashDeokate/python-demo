# Q1. Create an Account class with a constructor (acc_no, holder_name, balance). (4)
# Q2. Create objects and display account details. (4)
# Q3. Make balance private and add a getter. Only allow changes through deposit/withdraw. (4)
# Q4. Implement deposit(), withdraw() and apply_interest(). (4)
# Q5. Create a Bank class that stores accounts and finds an account by acc_no. (4)
# Q6. Handle a negative deposit and insufficient balance using exceptions. (4)
# Q7. Use the random module to generate a 4-digit PIN for every new account. (4)
# Q8. Create SavingsAccount and CurrentAccount subclasses. Override withdraw() so Savings has a minimum balance of ₹1000 and Current allows an overdraft up to ₹5000. (4)
# Q9. Operator overloading: overload + to transfer money (acc1 + 500) and > to compare balances (acc1 > acc2). (4)
# Q10. Simulate two threads withdrawing from the same account and use threading.Lock to prevent a wrong balance. (4)

# Case Study 2 - Bank Account System
import random
import threading
import time


# Q1 - Account class with constructor
class Account:
    def __init__(self, acc_no, holder_name, balance=0):
        self.acc_no = acc_no
        self.holder_name = holder_name
        self.__balance = balance               # Q3 - private
        self.pin = random.randint(1000, 9999)  # Q7 - random module
        self.lock = threading.Lock()           # used in Q10

    # Q3 - getter only (no direct setter, balance changes via deposit/withdraw)
    def get_balance(self):
        return self.__balance

    def _update_balance(self, amount):         # protected helper for subclasses
        self.__balance += amount

    # Q4 - business logic
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")   # Q6
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdraw amount must be positive")
        if amount > self.__balance:
            raise ValueError("Insufficient balance")              # Q6
        self.__balance -= amount

    def apply_interest(self, rate):
        self.__balance += self.__balance * rate / 100

    # Q9 - operator overloading
    def __add__(self, amount):                 # acc + 500 -> deposit
        self.deposit(amount)
        return self

    def __gt__(self, other):                   # acc1 > acc2 -> compare balances
        return self.get_balance() > other.get_balance()

    def __str__(self):
        return f"{self.acc_no} | {self.holder_name} | Balance: Rs. {self.get_balance():.2f}"

    # Q2 - display
    def display(self):
        print(self)


# Q8 - inheritance + overriding
class SavingsAccount(Account):
    MIN_BALANCE = 1000

    def withdraw(self, amount):                # overridden
        if self.get_balance() - amount < self.MIN_BALANCE:
            raise ValueError("Savings account must keep minimum Rs. 1000")
        super().withdraw(amount)


class CurrentAccount(Account):
    OVERDRAFT_LIMIT = 5000

    def withdraw(self, amount):                # overridden
        if amount <= 0:
            raise ValueError("Withdraw amount must be positive")
        if self.get_balance() - amount < -self.OVERDRAFT_LIMIT:
            raise ValueError("Overdraft limit of Rs. 5000 exceeded")
        self._update_balance(-amount)


# Q5 - container class
class Bank:
    def __init__(self, name):
        self.name = name
        self.accounts = []

    def add_account(self, acc):
        self.accounts.append(acc)

    def find_account(self, acc_no):
        for acc in self.accounts:
            if acc.acc_no == acc_no:
                return acc
        return None

    def display_all(self):
        print(f"\n--- {self.name} ---")
        for acc in self.accounts:
            acc.display()


# Q10 - thread-safe withdrawal using Lock
def atm_withdraw(acc, amount, person):
    with acc.lock:                             # only one thread at a time
        print(f"{person} checking balance: {acc.get_balance()}")
        time.sleep(1)
        try:
            acc.withdraw(amount)
            print(f"{person} withdrew {amount}. Left: {acc.get_balance()}")
        except ValueError as e:
            print(f"{person}: Error - {e}")


# ---------------- Main ----------------
bank = Bank("SBI Pune")
a1 = SavingsAccount(101, "Ram", 5000)
a2 = CurrentAccount(102, "Sita", 2000)
bank.add_account(a1)
bank.add_account(a2)
bank.display_all()
print("Ram's generated PIN:", a1.pin)

# Q6 - exception handling
for action in (lambda: a1.deposit(-100), lambda: a1.withdraw(4500), lambda: a2.withdraw(8000)):
    try:
        action()
    except ValueError as e:
        print("Error:", e)

a2.withdraw(4000)                              # allowed via overdraft
print("After overdraft:", a2)

# Q9 - operator overloading
a1 + 500
print("After a1 + 500:", a1)
print("a1 > a2 ?", a1 > a2)

a1.apply_interest(5)
print("After 5% interest:", a1)

# Q10 - two threads on the same account
t1 = threading.Thread(target=atm_withdraw, args=(a1, 3000, "Ram (ATM)"))
t2 = threading.Thread(target=atm_withdraw, args=(a1, 3000, "Ram (Online)"))
t1.start(); t2.start()
t1.join(); t2.join()

print("\nFind 102:", bank.find_account(102))
bank.display_all()
