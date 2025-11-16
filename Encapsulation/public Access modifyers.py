# Pablic Access modifyers 

# by defult every data member is public Access specifiers
# we con Access the anywhere in the program

#example

class sample ():
    def __init__(self):
        self.var=10
    def m1 (self):
        print(self.var)

obj1=sample()

print(obj1.var)
obj1.m1()