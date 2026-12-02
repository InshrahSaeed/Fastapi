
from fastapi_prac.pydentic.schema.models import BaseProducts, CreateProducts, ReadProducts, UpdateProducts,Product_status
from typing import Any
from fastapi import FastAPI, HTTPException, status


app = FastAPI()

products = {
    1001: {"name": "Wireless Mouse", "price": 18.99, "stock": 42, "warehouse": 1, "status": "active"},
    1002: {"name": "Mechanical Keyboard", "price": 64.99, "stock": 18, "warehouse": 2, "status": "active"},
    1003: {"name": "USB-C Hub", "price": 29.99, "stock": 35, "warehouse": 1, "status": "active"},
    1004: {"name": "Laptop Stand", "price": 39.99, "stock": 12, "warehouse": 3, "status": "low_stock"},
    1005: {"name": "Webcam", "price": 54.99, "stock": 25, "warehouse": 2, "status": "active"},
    1006: {"name": "Bluetooth Speaker", "price": 44.99, "stock": 30, "warehouse": 4, "status": "active"},
    1007: {"name": "External SSD", "price": 89.99, "stock": 10, "warehouse": 5, "status": "low_stock"},
}

def get_or_404(id: int) -> dict[str, Any]:
    if id not in products:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product with the given ID was not found!",
        )
    return products[id]


# We return a plain dict, so the schema goes in response_model=
# (it validates the output AND hides keys that are not in the schema)
@app.get("/product", )
def get_product(id: int)->ReadProducts:
    if id not in products:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Given id doesn't exist!")
    return ReadProducts(**products[id])


@app.post("/product", )
def create_product(data: CreateProducts) -> CreateProducts:
   
    new_id = max(products.keys()) + 1
    # name = data.name
    # price = data.price
    # stock = data.stock
    #products[new_id] = {"name": name, "price": price, "stock": stock} create dict using unpacking operator
    products[new_id] = {**data.model_dump(), "status":Product_status.active}  # type: ignore
     # convert to dict . short form of the above three lines 
    CreateProducts(**products[new_id])  # validate the new product
    return {"id": new_id}


### UPDATE (replace everything) - every field is required
@app.put("/product",response_model=UpdateProducts)
def replace_product(
    id: int, name: str, price: float, stock: int,
) -> dict[str, Any]:
    get_or_404(id)                       # must exist first
    products[id] = {"name": name, "price": price, "stock": stock}
    return products[id]


### UPDATE (partial) - body holds only the fields to change
@app.patch("/product")
def update_product(id: int, body:UpdateProducts) -> dict[str, Any]:#body is a dict we will recieve only the fields that we want to update from the client. we will use this dict to update the existing product.
    data=body.model_dump(exclude_unset=True) #Bohot Important: exclude_unset=True ka matlab: jo fields user ne nahi bheji, unhein dictionary mein shamilmat karo. Warna na bheji gayi optional fields None ban kar purani values ko overwrite kar deti hain (misaal: sirfprice badli, lekin name aur stock None ho gaye). Agar data bilkul khali ho to error do.
    if not data:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "No data provided to update")
    products[id].update(data)          # only the given keys change
    return products[id]


### DELETE
@app.delete("/product",response_model=BaseProducts)
def delete_product(id: int) -> dict[str, str]:
    get_or_404(id)                       # pop() would raise KeyError otherwise
    products.pop(id)
    return {"detail": f"Product with id #{id} is deleted!"}


# @app.patch("/product", response_model=ProductRead)
# def update_product(id: int, body: ProductUpdate):
#     if id not in products:
#         raise HTTPException(status.HTTP_404_NOT_FOUND, "Given id doesn't exist!")

#     # exclude_none=True -> only fields the client really sent
#     data = body.model_dump(exclude_none=True)
#     if not data:
#         raise HTTPException(status.HTTP_400_BAD_REQUEST, "No data provided to update")

#     products[id].update(data)
#     return products[id]


# @app.delete("/product")
# def delete_product(id: int) -> dict[str, str]:
#     if id not in products:
#         raise HTTPException(status.HTTP_404_NOT_FOUND, "Given id doesn't exist!")
#     products.pop(id)
#     return {"detail": f"Product with id #{id} is deleted!"}