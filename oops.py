# class and object
class mobile:
    pass
    
m1 = mobile()
m2 = mobile()

m1.brand = "samsung"
m1.price = 20000
m2.brand = "apple"
m2.price = 60000

print(m1.brand)
print(m1.price)
print(m2.brand)
print(m2.price)

# constructor
class student:
    def __init__(self,name,age,marks):
        self.name = name
        self.age = age
        self.marks = marks

s1 = student("rahul", 19, 85)
s2 = student("priya", 20, 92)

print(s1.name,s1.age,s1.marks)
print(s2.name,s2.age,s2.marks)

# instance method
class mobile:
    def __init__(self,brand,price):
        self.brand = brand
        self.price = price

    def display(self):
        print(self.brand)
        print(self.price)

m1 = mobile("Samsung", 20000)
m2 = mobile("apple",60000)

m1.display()
m2.display()

# class method
class Student:
    college = "Dalmia College"

    def __init__(self, name):
        self.name = name

    def display_name(self):
        print("Name:", self.name)

    @classmethod
    def display_college(cls):
        print("College:", cls.college)


s1 = Student("Rahul")
s2 = Student("Priya")

s1.display_name()
s2.display_name()

Student.display_college()

# static method
class Calculator:

    @staticmethod
    def add(a, b):
        print(a + b)

Calculator.add(10, 20)

"""Method	         Parameter	               Use
Instance Method  	  self	         Object ka data
Class Method	       cls	                Class ka data
Static Method	 None automatically	   Independent task"""