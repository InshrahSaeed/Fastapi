from fastapi import FastAPI

app = FastAPI()

def student_info(name:str, age:int , cgpa:float)-> dict[str, str|int|float]:
    student_dict: dict[str, str|int|float] = {
        'name': name,
        'age': age,
        'cgpa': cgpa
    }
    return student_dict
student_list:list[dict[str,str|int|float]] = []
def decorator():
    def wrapper():     
        print("Before function execution")
        # func()
        print("After function execution")   
    return wrapper

@decorator()
def greet():
    print("Hello, welcome to the student management system!")

greet()

s1=student_info("John Doe", 20, 3.5)
s2=student_info("Jane Smith", 22, 3.8)
s3=student_info("Alice Johnson", 21, 3.9)
student_list.append(s1)
student_list.append(s2)
student_list.append(s3)

department: tuple[str,...]=("CS","SE","IT","DS")
print(department)

class Student:
    def __init__(self,name:str, age:int , cgpa:float):
        self.name=name
        self.age=age
        self.cgpa=cgpa

std1=Student("ali", 20, 3.5)
std2=Student("sara", 23, 2.5)
print (std1.name, std1.age, std1.cgpa)
print (std2.name, std2.age, std2.cgpa)
print(student_list)