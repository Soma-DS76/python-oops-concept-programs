# CHAINING

# this the process of accessing parrent class constructor or method  from child class constructer (or) method when the 
# parent class functionalities is overidden with child class functionalities

# chainig can be done in 2 class 1. consructor chining 2. method chaining

# 1 method chaining
   # the process of accessing the parent class method from child class method when parent class method overriden whith child class method
# this con be don in 2 ways 
 # using super class (syntax = super().method name())
 # using class refferance (syntax = class refferene.method (self))

# inheritance is madetari while using the super class
# If we are using chaining usigclass reffernce inheritance is optional

class parent:
    def m1 (self):
        print ('m1 of class parrent')

    def m3(self):
        print('m3 of class child')

class  child(parent):
        def  m1 (self):
            super().m1()
            print('m1 of class child')
        def m2 (self):
             print('m2 of class child')
obj = child()
obj.m1()
