import json
from account import Account

class SavingsAccount(Account):
    def withdraw(self, amount):
        if self.get_balance() - amount >= 1000:
            self._deduct(amount)
            self.transactions.append("Withdrawn " + str(amount))
            return True
        return False

class CurrentAccount(Account):
    def withdraw(self, amount):
        if amount <= self.get_balance():
            self._deduct(amount)
            self.transactions.append("Withdrawn " + str(amount))
            return True
        return False

class Bank:
    def __init__(self):
        self.accounts = {}
        self.load_data()

    def create_account(self, acc_type, name, acc_no, balance):
        if acc_type.lower() == "savings":
            account = SavingsAccount(name, acc_no, balance)
        else:
            account = CurrentAccount(name, acc_no, balance)
        self.accounts[acc_no] = account
        self.save_data()

    def find_account(self, acc_no):
        return self.accounts.get(acc_no)

    def deposit(self, acc_no, amount):
        acc = self.find_account(acc_no)
        if acc and acc.deposit(amount):
            self.save_data()
            return True
        return False

    def withdraw(self, acc_no, amount):
        acc = self.find_account(acc_no)
        if acc and acc.withdraw(amount):
            self.save_data()
            return True
        return False

    def transfer(self, acc1, acc2, amount):
        sender = self.find_account(acc1)
        receiver = self.find_account(acc2)
        if sender and receiver and sender.withdraw(amount):
            receiver.deposit(amount)
            sender.transactions.append("Transferred " + str(amount) + " to " + acc2)
            receiver.transactions.append("Received " + str(amount) + " from " + acc1)
            self.save_data()
            return True
        return False

    def save_data(self):
        data = {}
        for acc_no, acc in self.accounts.items():
            data[acc_no] = {
                "name": acc.name,
                "balance": acc.get_balance(),
                "transactions": acc.transactions,
                "type": acc.__class__.__name__
            }
        with open("data.txt", "w") as f:
            json.dump(data, f)

    def load_data(self):
        try:
            with open("data.txt", "r") as f:
                data = json.load(f)
                for acc_no, info in data.items():
                    if info["type"] == "SavingsAccount":
                        acc = SavingsAccount(info["name"], acc_no, info["balance"])
                    else:
                        acc = CurrentAccount(info["name"], acc_no, info["balance"])
                    acc.transactions = info["transactions"]
                    self.accounts[acc_no] = acc
        except:
            pass