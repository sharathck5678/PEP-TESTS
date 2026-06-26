# class Student:
#     college = "LPU"

#     def greet(self):
#         return "hi"

# s1 = Student()
# print(s1.greet())

class Student:
    college="LPU"
    def __init__ (self, roll, name):
        self.roll=roll
        self.name=name
    @classmethod
    def greet(cls):
        return f"Welcome to {cls.college}"
    def student_info(self):
        return f"Roll: {self.roll}, Name: {self.name}"
    
s1=Student(101,'Aman')
print(s1.greet())
print(s1.student_info())
