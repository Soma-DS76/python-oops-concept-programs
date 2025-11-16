# inheritans is the propaties from two ar more parent class and gives than to single child class is called multiple inheritans

class p1:
    v1=7
    v2=9

class p2:
    v3=9
    v4=8
class p3:
    v5=5
    v6=20
class child(p1,p2,p3):
    pass
obj=child()
print(obj.v6)

# EXAMPLE 

class fother:
    def function(self):
        print('money')
        print('scrolding')

class mother:
    def function(self):
        print('cocking')

class child(fother,mother):
    def function(self):
        print('drinking')
        print('lazy')

        super().function()
        print('<------------------------>')

        # we shuld use the class refference in the chaining if multiple inheritance is hapaning
        fother.function(self)
        mother.function(self)

obj=child()
obj.function()

class parent1():
    def m1 (self):
       self.val1 =1
       self.val3= 2

class parent2():
    def m2 (self):
       self.val4 =10
       self.val5 = 20
    
class child(parent1,parent2):
    def m1 (self):
      super().m2() # super is one method ( parentises ) is compalsery and function name shuld not be a same
      parent1.m1(self) # calling class reference not matters functon name but self is mandatery
      self.val1 =100
      self.val2 = 200
      print('child')

obj=child()
obj.m1()
print(obj.val1)
print(obj.val5)
print(obj.val3)
