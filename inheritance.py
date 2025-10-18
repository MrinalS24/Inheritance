class Person():
    def __init__(self, name, gender, age, dob, nationality):
        self.name = name
        self.gender = gender
        self.age = age
        self.dob = dob
        self.nationality = nationality
    
    def display(self):
        print(f"My name is {self.name}. I am {self.age} years old. I am a {self.gender}.\
               My date of birth is {self.dob}. I am from {self.nationality}.")
        
class Employee(Person):
    def __init__(self, employee_id, designation, company, name, gender, age, dob, nationality):
        super(). __init__(name, gender, age, dob, nationality)
        self.employee_id = employee_id
        self.designation = designation
        self.company = company
    
    def display(self):
        super().display()
        print(f"My employee id is {self.employee_id}. I work at {self.company} as a {self.designation}.")


class Student(Person):
    def __init__(self, roll_no, school_name, grade, name, gender, age, dob, nationality):
        super().__init__(name, gender, age, dob, nationality)
        self.roll_no = roll_no
        self.school_name = school_name
        self.grade = grade
    
    def display(self):
        super().display()
        print(f"My roll no. is {self.roll_no}. I go to {self.school_name}. I am in grade {self.grade}")


ryan = Employee(109078, "Financer", "Apple", "Ryan", "Male", "25", "24/07/2000", "America")
ryan.display()

mellanie = Student(36, "Oxford", "10", "Mellanie", "Female", "23", "13/05/2002", "London")
mellanie.display()