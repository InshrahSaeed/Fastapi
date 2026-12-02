from operator import gt, lt
from typing import Dict, Optional,Literal
from pydantic import BaseModel,Field,EmailStr,field_validator, model_validator
import random
from enum import Enum

class Gender(str,Enum):
    MALE = "Male"
    FEMALE = "Female"


def Random()->int:
    value=random.randint(1,100)
    return value

class Student(BaseModel):
    name: str= Field(max_length=20,default=None)
    age: int  = Field(gt=0,strict=True)
    # By default Pydantic '20' (string) ko 20 (int) bana deta hai. Agar hum ye nahi chahte to strict=True lagatehain

    #Jab koi field sirf fixed (pehle se tay) values le sakti ho (jaise gender: Male/Female), to Literal yaEnum use karte hain.
    gender:Literal["Male","Female"] #literal mein sirf wahi values allowed hain jo humne define ki hain. Agar koi aur value di to error aayega.

    gender:Gender #enum ka use karne par bhi wahi kaam hota hai jo literal ka use karne par hota hai. Enum ka fayda ye hai ki agar humne bahut saari values define karni ho to unhe ek jagah define karke baar baar use kar sakte hain. Literal mein har jagah alag alag define karna padta hai

    cgpa:float= Field(gt=0, lt=100 )
    hostel:bool
    contact:Dict[str,str] = Field(Description="Emergency contact")
    interest:list[str]
    emergency:Optional[str]=None

    registration_no:int= Field(gt=0,le=100,default_factory=Random)#Agar default=1 do to har object ki value 1 hogi. Agar har naye object ki alag value chahiye (jaise random), to default_factory mein function do. Har naya object banne par wo function chalta hai.

  
    Email:EmailStr # email format khud check hoga
    #FIELD VALIDATION
    #AFTER MODE
    @field_validator("Email")
    @classmethod
    def email_validation(cla,value):
        if not str(value).endswith('.edu'):
            raise ValueError ("email must ends with .edu")
        return value

    #BEFORE MODE
    @field_validator("age", mode="before")
    @classmethod
    def email_validation(cls,value):
        if not isinstance(value,int):
            raise ValueError("Age must be an integer")
        return value

    
    #DATA TRANSFORMATION
    @field_validator("name")
    @classmethod
    def name_validation(cls,value):
        return value.upper()

    #MODEL VALIDATOR   it access the whole model and can validate multiple fields at once. It is used when we want to validate the relationship between multiple fields.
    @model_validator()
    @classmethod
    def model_validation(cls,model):
        if model.age<18:
            raise ValueError("Age must be grater then 18")
        if model.cgpa<2.0:
            raise ValueError("CGPA must be grater then 2.0")
        return model    
    
    
student_dict={
    "name":"ali", 
    "age":21,
    "cgpa":3.9,
    "hostel":True,
    "contact":{"father":"vffh"},
    "interest":['coding','sports'],
    "gender":"Male",
    "Email":"ali@example.edu"
    }

student=Student(**student_dict)
print(student)

#SERIALIZATION
serialization= student.model_dump()#convert pydentic obj into simple python dictionary
print("pyd obj->pyt dict")
print(serialization)
serialization= student.model_dump_json()#convert pydentic obj into JSON
print("pyd obj->JSON")
print(serialization)


#include and Exclude
serialization= student.model_dump(include={"name","cgpa"})#convert pydentic obj into simple python dictionary
print("pyd obj->pyt dict")
print(serialization)
serialization= student.model_dump_json(exclude={"hostel","contact","emergency"})#convert pydentic obj into JSON
print("pyd obj->JSON")
print(serialization)