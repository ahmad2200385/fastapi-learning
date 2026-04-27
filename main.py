from fastapi import FastAPI, Request, Response
from mockData import products
from dtos import ProductDTO

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello, World!"}

# @app.get("/contact")
# def contact():
#     return {"message": "Contact us at example@email.com"}

@app.get("/products")
def get_products():
    return products

## Path Params..
@app.get("/product/{product_id}")
def get_one_product(product_id: int):

    for one_product in products:
        if one_product.get("id") == product_id:
            return one_product
    return {
        "error": "Product not found"
    }


#query params

@app.get("/greet")
def greet_user(request: Request):
    query_params = dict(request.query_params)
    
    return {"greeting": f"Hello {query_params.get('name')}, Your age is {query_params.get('age')}"
            }


## different methods

## body , headers-request headers, query params 
@app.post("/create_product")
def create_product(data: ProductDTO):
    data = data.model_dump()
    products.append(data)
    return {"message": "Product created successfully...", "data":products}


@app.put("/update_product/{product_id}")
def update_product(data: ProductDTO, product_id: int):

    for index, one_product in enumerate(products):
        if one_product.get("id") == product_id:
            products[index] = data.model_dump()
            return {"message": "Product updated successfully...", "data":data}

    return {"message": "Product not found"}


## How to validate data
## How to call different methods
