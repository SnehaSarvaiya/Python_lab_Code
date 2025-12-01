class Employee:
    def __init__(self,name,base_salary):
        self.name = name
        self.base_salary = base_salary
    def compute_salary(self):
        return self.base_salary
class Manager(Employee):
    def __init__(self,name,base_salary,bonus):
        super().__init__(name,base_salary)
        self.bonus = bonus
    def compute_salary(self):
        return self.base_salary + self.bonus
obj = Manager("Sneha",5000,1500)
print(f"Manager Name: {obj.name}")
print(f"Total Salary: {obj.compute_salary()}")