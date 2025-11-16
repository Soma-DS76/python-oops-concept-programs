class Animal:
    legs = '4 legs'
    eyes = '2 eyes'

dog = Animal()
cat = Animal()
harce = Animal()
Moncky = Animal()

# by accessing class variable using object refference
print(dog.eyes,dog.legs)
print(cat.eyes,cat.legs)
print(Moncky.eyes,Moncky.legs)

# by accessing class variable using class refference
print(Animal.eyes,Animal.legs)

# modifing the class veriables using object refference it only that object is get effected 
dog.eyes='3 eyes'

# affeter modification
print(dog.eyes,dog.legs)