'''
    A. Setup
        1. Create environment.
            [python3 -m venv myenv]
            myenv is the name of the virtual environment. It can be any preferred name.
        2. Activate the environment created in the previous step.
            [source myenv/bin/activate]
            To deactivate the environment just use "deactivate" command.
        3. Install FastAPI annd Uvicorn server in this environment.
            [pip install fastapi uvicorn]
    B. Start the server.
        1. [uvicorn main:app --reload]
            main is the name of the main.
            app is the object of the FastApi
'''

from  fastapi import FastAPI
from models import Product
from database_config import session, engine
import database_models

app = FastAPI()

database_models.Base.metadata.create_all(bind = engine)

products = [
    Product(id = 1, name = "Car", description = "BMW", price = 25000000, quantity = 1),
    Product(id = 2, name = "Bike", description = "Kawasaki", price = 2500000, quantity = 2),
    Product(id = 3, name = "Car", description = "Mercedes", price = 30000000, quantity = 1),
]

def init_db():
    # db connection
    db = session()

    count = db.query(database_models.Product).count

    # query
    if count == 0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))

    db.commit()

init_db()

@app.get("/")
def greet():
    return "Hello World!"

@app.get("/about")
def about():
    return "This is a FastAPI practice project"

@app.get("/products")
def get_products():
    return products

@app.get("/products/{id}")
def get_product_by_id(id: int):
    for product in products:
        if product.id == id:
            return product
        
    return "Product not found"

@app.post("/products")
def add_products(product: Product):
    products.append(product)
    return product

@app.put("/products")
def update_product(id: int, product: Product):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = product
            return "Product updated successfully"
        
    return "Product not found"

@app.delete("/products")
def delete_product(id: int):
    for i in range(len(products)):
        if products[i].id == id:
            del products[i]
            return "Product deleted successfully"        
    return "Product not found"