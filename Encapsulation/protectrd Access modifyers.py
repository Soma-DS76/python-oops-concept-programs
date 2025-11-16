# this are created by  using a single ( _ ) underscore before the data menber ar method
# This Access specifiers con be access only inside same package 

# Example 1

# class sample:
#     def __init__(self):
#         self._var = 10

#     def _m1(self):
#         print(self._var)

# obj = sample()
# print(obj._var)
# obj.m1()

# Example 2 

class Student:
    def __init__(self,name,marks):
        self._name=name
        self._marks=marks
    def _display(self):
        print('Name:',self._name)
        print('Maeks',self._marks)

class Result(Student):
    def show_result(self):
        if self._marks >= 35:
            print(self._name,'has passed')
        else:
            print(self._name,'has Failed ')

obj= Result("Somalinga",80)
obj._display()
obj.show_result()
