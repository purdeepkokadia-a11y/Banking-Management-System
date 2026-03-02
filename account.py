from abc import ABC, abstractmethod

class Account(ABC):
    def __init__(self, name, acc_no, balance):
        self.name = name
        self.acc_no = acc_no
        self.__balance = balance
        self.transactions = []

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.transactions.append("Deposited " + str(amount))
            return True
        return False

    def get_balance(self):
        return self.__balance

    def _deduct(self, amount):
        self.__balance -= amount

    @abstractmethod
    def withdraw(self, amount):
        pass