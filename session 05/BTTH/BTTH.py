from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000}
]

class CreateProduc(BaseModel):
    name: str = Field(..., min_length=1)
    price: float = Field(..., gt=0)


# API 1: Thêm sản phẩm: POST /products
@app.post("/products")
def create_product(product: CreateProduc):
    new_id = max([p["id"] for p in products], default=0) + 1

    new_product = {
        "id": new_id,
        **product.dict()
    }

    products.append(new_product)
    return {
        "statusCode": 201,
        "message": "Thêm sản phẩm mới thành công",
        "data": new_product
    }


# API 2: Lấy danh sách sản phẩm: GET /products
@app.get("/products")
def get_all_products():
    if not products:
        return {
            "message": "Danh sách trống!"
        }
    
    return [p for p in products]

# API 3: Xóa sản phẩm: DELETE /products/{product_id}
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for p in products:
        if p["id"] == product_id:
            products.remove(p)
            return {
                "message": "Xóa sản phẩm thành công"
            }
    
    return {
        "detail": "Product not found"
    }

