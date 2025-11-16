# class method is created by using  @ class method decorater   
# class method carrier one mandatary argumant class which stores the address of the class.
# class method is accessed by using object refference as well as class refference
# class method is used to modify the class method

# accessing class method using object refference
           # syntax --->  objec trefference.classmethod()

# accessing class method using class refference
           # syntax --->  class refference.classmethod()

# Example 01
class sample():
    a = 4
    b = 5
    @ classmethod
    def m1 (cls):
        print(f'cls={cls}')

obj1 = sample()
obj2 = sample()

print(sample)

# accessing classmethod using obj_refference
obj1.m1()

# accessing classmethod using class_refference
sample.m1()

# Example 02

class sample():
    a=40
    b=15
    @ classmethod
    def m1 (cls):
        # modifying class variable using class method
        cls.b = 30
obj1 = sample()
obj2 = sample()

print(sample.b)

sample.m1()
print(obj1.b)

