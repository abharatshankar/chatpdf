from fastapi import FastAPI
from database import session,  engine
from model import Product
import database_model

app = FastAPI()

@app.get("/")
def home():
    return "welcome to fastAPI"

database_model.Base.metadata.create_all(bind=engine)

productsList = [
        Product(id=1,name='Laptop',description='apple laptop'),
        Product(id=2,name='Laptop',description='windows laptop'),
        Product(id=3,name='Laptop',description='asus laptop'),
        Product(id=4,name='Laptop',description='ibm laptop'),
    ]

def init_db():
    db = session()
    for item in products:
        db.add(database_model.Product(**item.model_dump()))
    

@app.get("/products")
def products():
    db = session()
    return productsList

@app.get("/product/{id}")
def product_by_id(id: int):
    for product in productsList:
        if(product.id == id):
            return product
        

@app.post('/product')
def add_product(product: Product):
    productsList.append(product)
    return 'product added successfully'

@app.put("/product")
def update_product(id: int,product: Product):
    for p in productsList:
        if(p.id == id):
            return 'Product updated successfully'
    
    return 'Product not found'

