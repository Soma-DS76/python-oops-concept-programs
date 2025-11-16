# This is the proccess of accessing the proparties and Functionalities from a single parent class to tow or more child class 
# is called Hierrcial inherytances
class A:
    v1=2
class B(A):
    v2=1
class C(A):
    v3=7

obj=C()
print(obj.v1)
obj=B()
print(obj.v1)

# EXAMPLE

class banck:
    def __init__(self,name,mobno,balance):
        self.name=name
        self.mobno=mobno
        self.balance=balance
        
    def withdrow(self):
        amount= int(input('Enther the amount to withdrow:'))
        self.balance-amount
        print(f'avalable balance={self.balance}')

class payment(banck):
    def __init__(self,name,mobno,balance):
        super(). __init__(name,mobno,balance)

    def withdrow(self):
        super().withdrow()

class gpay(banck):
    def __init__(self, name, mobno, balance):
        super().__init__(name, mobno, balance)
    def withdrow(self):
        super().withdrow()

user1=payment('soma',10000,1000)
user1.withdrow()


