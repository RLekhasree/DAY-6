class Phone:

    def __init__(self,brand,model):
        self.brand = brand
        self.model = model

    def mobile(self):
        print(f"This is {self.brand} {self.model}")


class Vivo(Phone):

    def call(self):
        print(f"Calling from {self.brand} ...")

class Iqoo(Phone):

    def call(self):
        print(f"Calling from {self.brand} ...")

class Bank:

    def __init__(self,name,balance):
        self.name = name
        self.__balance = balance

    def get_balance(self):
        print(self.__balance)
    
    def set_balance(self,amount):
        self.__balance +=amount

kotak = Bank("Tharun",1000)
kotak.get_balance()
kotak.set_balance(500)
kotak.get_balance()


from abc import ABC,abstractmethod

class Sim(ABC):

    def __init__(self,name):
        self.name = name
    
    @abstractmethod
    def call(self):
        pass

    def sms(self):
        print(f"SMS sent Successfully by {self.name}")

#s1 = Sim("jio")
#s1.sms()


class NegativeWithdraw(Exception):
    pass

balance = 1000

try:
    withdraw = int(input())
    if withdraw>balance:
        raise NegativeWithdraw("Insufficient funds")
except NegativeWithdraw as e:
    print("Error",e)
        