class employee:
    
    def __init__(self,salary,name,bond):#constructor
        self.salary = salary
        self.name = name
        self.bond = bond
    
    def get_salary(self):
        return self.salary
    
    def get_info(self):
        print(f"employee name {self.name}")
    
e1 = employee(34000,"John",4)
print(e1.get_salary())
print(e1.get_info())