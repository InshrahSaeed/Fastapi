from fastapi import FastAPI,HTTPException,status
from typing import Any

app = FastAPI()

products={
    1001:{"name":"Laptop","price":80000,"stock":10},
    1002:{"name":"Mobile","price":30000,"stock":20},
    1003:{"name":"Tablet","price":25000,"stock":15},
    1004:{"name":"Headphones","price":5000,"stock":50},
}

@app.get("/products")
def get_products(id:int)->dict[int,dict[str,Any]]:
    if id not in products:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Product not found")
    return {id: products[id]}
@app.post("/products")
# def add_product(id:int, name:str, price:float, stock:int)->dict[str,str]:
#     if id in products:
#         raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Product already exists")
#     products[id]={"name":name,"price":price,"stock":stock}
#     return {"message":"Product added successfully"}
def create_product(name:str, price:float, stock:int)->dict[str,str]:
    if id in products:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Product already exists")
    products[id]={"name":name,"price":price,"stock":stock}
    return {"message":"Product added successfully"}