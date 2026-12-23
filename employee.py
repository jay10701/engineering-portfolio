class Employee:
    def __init__(self, name, basicsalary, allowance):
        self.name = name
        self.basicsalary = basicsalary
        self.allowance = allowance
    def calculatesalary(self):
        total = self.basicsalary + self.allowance
        return total 
    def displaydetails(self):
        print(f"Employee:{self.name }") 
        print(f"basic salary:{self.basicsalary}")
        print(f"allowance:{self.allowance}")
        print(f"total salary:{self.calculatesalary()}")
        
employee1 = Employee("Joseph",4000,5000)  
employee2 = Employee("Mary",2000,6000)      
employee3 = Employee("John",3000,5000)

employee1.displaydetails()      
print("------------")
employee2.displaydetails()
print("------------")
employee3.displaydetails()
  