# the process of aquiring the functionalities and properties from one sub class to anther sub class is called multi-level inheritance

# Example
class parent :
    num1=4
    num2=6

class child(parent):
    num3 = 30
class sub_child(child):
    num3=2
    num1=5

obj=sub_child()
print(obj.num1) 
print(obj.num2) 
print(obj.num3)

print('<----------------------------------------------------------------->')

# Example using method chaining

class person:
    def set_person(self,name,age):
        self.name=name
        self.age=age
        # return self
class Student(person):
    def set_student(self,S_Id,course):
        self.S_Id = S_Id
        self.course = course
        # return self
class GraduateStudent(Student):
    def Set_project(self,project_name):
        self.project_name=project_name
        # return self
    def show_details(self):
        print(f'Name: {self.name}')
        print(f'Student ID: {self.S_Id}')
        print(f'Age: {self.age}')
        print(f'Course: {self.course}')
        print(f'Project: {self.project_name}')
        

obj=GraduateStudent()
obj.set_person('D somalinga',23)
obj.set_student('ST404','Computr Science')
obj.Set_project('IA chatbot')

obj.show_details()

# obj.set_person('D somalinga',23)\
#    .set_student('ST404','Computr Science')\
#    .Set_project('IA chatbot')

# obj.show_details()
print('<----------------------------------------------------------------->')

# Example using cunstructor chaining

class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
        # return self

class Student(person):
    def __init__(self,name,age,S_Id,course):
        super().__init__(name,age)
        self.S_Id = S_Id
        self.course = course
        # return self

class GraduateStudent(Student):
    def __init__(self,name,S_Id,age,course,project_name):
            super(). __init__(name,age,S_Id,course)
            self.project_name =project_name
        # return self

    def show_details(self):
        print(f'Name: {self.name}')
        print(f'Student ID: {self.S_Id}')
        print(f'Age: {self.age}')
        print(f'Course: {self.course}')
        print(f'Project: {self.project_name}')
        

obj=GraduateStudent('D somalinga',23,'ST404','Computr Science','IA chatbot')
obj.show_details()