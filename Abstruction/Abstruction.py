from abc import ABC, abstractmethod

class Bike (ABC):
    @abstractmethod
    def Engine (self):
        pass 
    def Wheels(self):
        print('2 wheels')
    
class RoyalEnfield(Bike):
    def Engine (self):
        print('650 cc')

class Hero(Bike):
    def Engine (self):
        print('120 cc')

class R15(Bike):
    def Engine (self):
        print('150 cc')

obj1 =  RoyalEnfield()
obj1.Engine()
obj1.Wheels()
RoyalEnfield.Engine(2)
obj2 = Hero()
obj2.Engine()
obj2.Wheels()
obj3 = R15()
obj3.Engine()
obj3.Wheels()