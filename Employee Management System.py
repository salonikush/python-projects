class person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def display_person(self):
        print("name: ",self.name)
        print("age: ",self.age)

class employee(person):
    def __init__(self, name, age, salary):
        super().__init__(name, age)
        self.salary = salary

    def display_employee(self):
        self.display_person()
        print("salary: ", self.salary)

e1 = employee("rahul", 22, 30000)
e1.display_emplaoyee()


