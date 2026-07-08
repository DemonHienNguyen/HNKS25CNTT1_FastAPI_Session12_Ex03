from fastapi import FastAPI, status, HTTPException
from database import Base, engine, data_base
from schema import ShipmentUpdate
from logic import update_shipment_service

app = FastAPI()
        
Base.metadata.create_all(bind= engine)

@app.put("/shipments/{shipment_id}", status_code=status.HTTP_200_OK)
async def update_shipments(db:data_base, shipment_id: int, shipment_update: ShipmentUpdate):
    check = update_shipment_service(db, shipment_id, shipment_update)
    if not check:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Lỗi không tìm thấy mã vận với {shipment_id}"
        )
    return {
        "message": "Cập nhật mã đơn thành công !"
    }