# GETOR METHOD (get the attribut )

# is used to access print data out side the class 

class sample():
    def __init__(self):
        self.__var = 10

    def gettor(self):
        return self.__var
    
    def settor(self):
        self.__var = 30

obj = sample() 
print(obj.gettor())
obj.settor()
print(obj.gettor())
