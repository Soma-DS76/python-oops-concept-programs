class Models():
    Brand = 'TOYOTA'
    Made_in = 'INDIA'
    def __init__(self,model,price):
        self.model=model
        self.price=price

object1= Models('Toyota Glanza','Rs.7.21 Lakh')
object2= Models('Fortuner','Rs.9.22 Lakh')
object3= Models('Toyota Innova Crysta ','Rs.10.95 Lakh')
object4= Models('Toyota Urban Cruiser Hyryder ','Rs.10.95 Lakh')
object5= Models('Toyota Camry ','Rs.6.39 Lakh')

print(object1.model,object1.price)
print(object2.Brand,object2.model,object2.price,object2.Made_in)
print(object3.Brand,object3.model,object3.price,object3.Made_in)
print(object4.Brand,object4.model,object4.price,object4.Made_in)
print(object5.Brand,object5.model,object5.price,object5.Made_in)  



