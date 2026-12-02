from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

import database_model
from database import SessionLocal, engine
from models import ProductSchema

# Creates the "product" table in PostgreSQL automatically if it doesn't exist yet
database_model.Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def greet():
    return "Hello, welcome to FastAPI!"

products_list = [
    ProductSchema(id=1, name="Rishi", price=1000, quantity=10),
    ProductSchema(id=2, name="rijo", price=1000, quantity=5),
]

@app.get("/products")
def get_products():
    return products_list

@app.get("/products/{id}")
def get_product_by_id(id: int):
    for product in products_list:
        if product.id == id:
            return product
    return {"error": "Product not found"}

@app.post("/products")
def add_product(product: ProductSchema):
    products_list.append(product)
    return {"message": "Product added successfully", "product": product}

@app.put("/products/{id}")
def update_product(id: int, updated_product: ProductSchema):
    for i in range(len(products_list)):
        if products_list[i].id == id:
            products_list[i] = updated_product
            return {"message": "Product updated successfully", "product": updated_product}

    return {"error": "Product not found"}

@app.delete("/products/{id}")
def delete_product(id: int):
    for i in range(len(products_list)):
        if products_list[i].id == id:
            deleted_product = products_list.pop(i)
            return {"message": "Product deleted successfully", "product": deleted_product}

    return {"error": "Product not found"}