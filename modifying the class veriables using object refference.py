class Details ():
    bacth = 'M32'
    Course = 'Cricket'
Rohith = Details()
Virat = Details()
Hardik = Details()
Bombra = Details()
ABD = Details()

# accessing the veriable by using object refference

print(f'Rohith {Rohith.bacth,Rohith.Course}')
print(f'Virat  {Virat.bacth,Virat.Course}')
print(f'Hardik {Hardik.bacth,Hardik.Course}')
print(f'Bombra {Bombra.bacth,Bombra.Course}')
print(f'ABD    {ABD.bacth,ABD.Course}')

# modifing the class veriables using object refference it only that object is get effected 

ABD.bacth='E33'
ABD.Course='Rugby'

print(f'ABD    {ABD.bacth,ABD.Course}')

print('<--------------------------------------->')

# modifing the class veriables using class refference  tha all  objects is get effected 
Details.bacth= 'E33'
Details.Course= 'Rugby'

print(f'Rohith {Rohith.bacth,Rohith.Course}')
print(f'Virat  {Virat.bacth,Virat.Course}')
print(f'Hardik {Hardik.bacth,Hardik.Course}')
print(f'Bombra {Bombra.bacth,Bombra.Course}')
print(f'ABD    {ABD.bacth,ABD.Course}')