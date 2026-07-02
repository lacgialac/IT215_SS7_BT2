from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": "PENDING"},
    {"id": 2, "customer_name": "Tran Thi B", "status": "SHIPPING"}
]

class StatusUpdate(BaseModel):
    status: str

@app.get("/orders/{order_id}")
def get_order(order_id: int):
    order= next((o for o in orders_db if o["id"] == order_id), None)
    if not order:
        raise HTTPException(status_code=404,detail="ko ton tai")
    return order
@app.get("/orders")
def get_all():
    return orders_db

@app.put("/orders/{order_id}/status")
def update_order_status(order_id: int, data: StatusUpdate):
    order = next((o for o in orders_db if o["id"] == order_id), None)
    
    if not order:
        raise HTTPException(status_code=404,
                            detail="khong tim thay")
        
    if data.status not in ["PENDING", "SHIPPING", "DELIVERED"]:
        raise HTTPException(status_code=400, 
                            detail="trangj thai ko hop le")
        
    if order:
        order["status"] = data.status

    return {"statusCode": 200, "message": "Cập nhật thành công", "data": order}