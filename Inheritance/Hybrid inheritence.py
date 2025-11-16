class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    
    def display_person(self):
        print(f'Name : {self.name}')
        print(f'Age : {self.age}')

class teacher(person):
    def __init__(self,name,age,subject,sal):
        person.__init__(self, name,age)
        
        self.subject=subject
        self.sal=sal
    
class student(person):
    def __init__(self,name,age,s_id,branch):
        person.__init__(self ,name,age)
       
        self.s_id= s_id
        self.branch=branch

class student_detailes(teacher,student):
    def __init__(self, name, age, s_id, subject, branch, sal):
        teacher.__init__(self, name, age, subject, sal)
        student.__init__(self, name, age, s_id, branch)

    def detailes(self):
        print(f'Name : {self.name}')
        print(f'Age : {self.age}')
        print(f'S ID : {self.s_id}')
        print(f'Subject : {self.subject}')
        print(f'Branch : {self.branch}')
        print(f'Sal : {self.sal}')



obj=student_detailes('soma',22,'ST404','python','CSE',75000)
obj.detailes()

print(student_detailes.mro())


