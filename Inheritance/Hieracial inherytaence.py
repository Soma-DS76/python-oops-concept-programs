# This is the process of accessing the properties and functionalities from a single parent to multiple child 

# class A:
#     val1=2

# class B(A):
#     val2=8

# class C(A):
#     val3=10

# obj1=C ()
# obj2=B()
# print(obj1.val1)
# print(obj2.val1)

# EXAMPLE

class Banck:
    def __init__(self,name,mobno,bal,pin):
        self.name=name
        self.mobno=mobno
        self.bal=bal
        self.pin=pin

    def Withdrow(self):
        count=3
        while count > 0:
            pin=int(input("Enther the 4 digit PIN NO : "))
            if self.pin==pin :
                amount=int(input("Enther the amount for widrowal : "))
                if 100<= amount <=10000:
                    self.bal-=amount
                    print('withdrawal Successful')
                    print(f'available balance {self.bal}')
                    return  # Exit the method after successful withdrawal else returns the same method againe
                else:
                    print('enter the valid AMOUNTH')
                
            else:
                count-=1
                print(f'Invalid PIN , Enther avalid PIN NO Yur {count} attepts left')
        else:
            print('You Entherd Wrong Pin no Many Times Tray Affter 24 Hours Latter ')
            
class PayTM(Banck):
    def __init__(sef,name,mobno,bal,pin):
        super().__init__(name,mobno,bal,pin)
    
    def withdrow(self):
        super().Withdrow()

class Google_Pay(Banck):
    def __init__(sef,name,mobno,bal,pin):
        super().__init__(name,mobno,bal,pin)
    
    def withdrow(self):
        super().Withdrow()

obj1=PayTM('Haedick',7676277885,1000000,7676)
obj2=Google_Pay('Virat',7788576762,9000000,7788)

obj1.withdrow()
obj2.withdrow()