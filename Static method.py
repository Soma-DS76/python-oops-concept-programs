# STATIC METHOD 

# static method is created by usig  @ sticmethod Decorater
# static method con not carries any mandatary argument
# static method we con not modify einther object veriable or class veriable

# syntax ------> # 1. object ref.staticmethod() 2. class ref.static method()

class sample():
    a=5
    b=8
    @staticmethod
    def m1 ():
        print ('m1 is excuting')

obj1=sample()
obj2=sample()

# accessing static method by using object refference
obj1.m1() 

# accessing static method by using class refference
sample.m1()