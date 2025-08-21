#Create a class "Programmer" for storing information of few programmers working at Microsoft.

class Programmer:
    def __init__(self,name,emp_id,designation):
        self.name=name
        self.emp_id=emp_id
        self.designation=designation
        
    def show_info(self):
        return f"{self.name} with emp_id = {self.emp_id} is {self.designation} at Microsoft."
    def __str__(self):
        return f"{self.name} with emp_id = {self.emp_id} is {self.designation} at Microsoft."
    def __repr__(self):
        return self.__str__()
    
Emp_01=Programmer("Varun Kumar",123,"Project Head")
print(Emp_01.show_info())

        