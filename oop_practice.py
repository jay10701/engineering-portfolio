class Student:
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course 
    def introduce(self):
        print(f"my name is {self.name},I am {self.age} years old and i study {self.course}.")
    def check_pass(self,marks):
        if marks >= 50:
            print("congratulations !!You have passed ")
        else:
            print("Sorry you have failed.")
student1 = Student("Joseph",21,"Electrical Engineering")
print(student1.name)
print(student1.age)
print(student1.course)

student2 = Student("Mary",20,"Computer Science")
print(student2.name)
print(student2.age)
print(student2.course)

student3 = Student("Brian",19,"Education Science")
print(student3.name)
print(student3.age)
print(student3.course)

student1.introduce()
student2.introduce()
student3.introduce()

student1.check_pass(75)
student2.check_pass(50)
student3.check_pass(62)
