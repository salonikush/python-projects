class student:
    college = "dalmia college"
    def __init__(self,name,age,marks):
        self.name = name
        self.age = age
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Marks:", self.marks)

    @classmethod    
    def display_college(cls):
        print("college: ", cls.college)

    @staticmethod
    def welcome():
        print("Welcome to Student Management System")
        
s1 = student("saloni",19,85)
s2 = student("krishna",20,92)

s1.display()
s2.display()
student.display_college()
student.welcome()