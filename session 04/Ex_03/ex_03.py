from fastapi import FastAPI

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]

@app.get("/products")
def  get_product(keyword: str = None, max_price: float = None):
    if max_price is not None and max_price < 0:
        return {"detail": "max_price không được âm"}
    
    filtered_products = products

    if keyword:
        filtered_products = [p for p in products if p["name"].lower() == keyword.lower()]
        
    if max_price:
        filtered_products = [p for p in products if p["price"] < max_price] 

    if not filtered_products:
        return {
            "message": "Không tìm thấy sản phẩm trong danh sách"
        }
    
    return filtered_products       
        
