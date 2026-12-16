class Person:
    def __init__(self,name,gender,age):
        self.name=name
        self.gender=gender
        self.age=age

    def display(self):
        print(self.name, self.gender, self.age)

class Student(Person):
    def __init__(self, name, gender, age,branch):
        Person.__init__(self, name, gender, age)
        self.branch=branch

    def display(self):
        Person.display(self)
        print(self.branch)

s = Student("Rutvi","F",20,"CSE")
s.display()