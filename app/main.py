from fastapi import FastAPI,HTTPException,Query
from service.products import get_all_products
app = FastAPI()

# @app.get("/products")
# def get_products_byID():
#     return get_all_products()

@app.get("/products")
def list_products(name:str = Query(default=None)):
    products = get_all_products()
    if name:

        needle = name.strip().lower()
        products = [p for p in products if needle in p.get("name","")]