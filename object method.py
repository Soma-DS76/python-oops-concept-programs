# object method is called by using def keyword inside the class.
# object method takes one mandatary argument.
# object method con be accessed by using object refference as well as class refferences.
# object method is used to modify the object.

# syntax ------>  1. object refference.objectmethod()  2. classrefference.objectmethod( object refference )



class object_method():
    a = 3
    b = 5
    def __init__(self):
        print('Constructer is executing')
    
    def m1 (self):
        print(self)

object1 = object_method()
object2 = object_method()

# Accessing object method using object refference
object1.m1()

# Accessing object method using clss  refference
object_method.m1(object1)


class mock():
    def __init__(self,a,b):
        self.a = a
        self.b = b

    def modify(self):
        # modifying obj variable using address of obj
        self.a = 100

obj1=mock(2,4)
obj2=mock(3,6)

print(obj1.a)
print(obj1.b)
print(obj1.a + obj1.b)

obj1.modify()

print(f'a={obj1.a}')

print(obj2.a)
print(obj2.a + obj1.a)

obj2.modify()
print(f'a={obj2.a}')

print(obj2.a)
print(obj2.a + obj1.a)
