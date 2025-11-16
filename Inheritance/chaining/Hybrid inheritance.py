# if therare 2 are more types of inheritance ia a module then it is hybrid inheritance

class A:
    pass
class B(A):
    pass
class C(A):
    pass
class D(B,C):
    pass

obj=D()
print(D.mro())

# mro()
# method resalving  order .
# This method is used to get order of class while excuting in a program.
# syntax <---> class name.mro()
# this method gives output in the form of [ list ]