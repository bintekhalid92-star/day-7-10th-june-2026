'''Create:

Parent class Employee → name, salary
Child class Manager → bonus

Display total salary.'''

class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

class Manager(Employee):
    def __init__(self, name, salary,bonus):
        super().__init__(name, salary)
        self.bonus=bonus
    
    
    def total_salary(self):
        return self.bonus + self.salary
        
m1 = Manager("Zain",100000,50000)
print(m1.total_salary())

