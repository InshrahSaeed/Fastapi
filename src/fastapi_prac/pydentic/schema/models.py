from enum import Enum 

from pydantic import BaseModel, Field
import random
def Random() -> int:
    
    value = random.randint(1, 20)
    return value
class Product_status(str,Enum):
    in_stock = "active"
    low_stock = "low_stock"
    out_of_stock = "out_of_stock"
class BaseProducts(BaseModel):
    name:str = Field(description="product title", min_length=1, max_length=100)
    price:float = Field(description="price in USD",  gt=0)
    stock:int = Field(description="product stock", ge=0)
    warehouse:int|None = Field(description="warehouse code", min_length=1, max_length=100, )
    # status:Product_status| None = Field(default=None, description="product status")

class CreateProducts(BaseProducts):
    pass
class ReadProducts(BaseProducts):
    status:Product_status = Field(description="product status", default=Product_status.in_stock)
class UpdateProducts(BaseModel):#Update model mein optional banane ke `liye dono kaam karne hain: type hint mein | None aur default=None.
    name:str|None = Field(description="product title", min_length=1, max_length=100, default=None)
    price:float|None = Field(description="price in USD",  gt=0, default=None)
    stock:int|None = Field(description="product stock", ge=0, default=None)
    warehouse:int|None = Field(description="warehouse code", min_length=1, max_length=100, default=None)
    status:Product_status| None = Field(default=None, description="product status")