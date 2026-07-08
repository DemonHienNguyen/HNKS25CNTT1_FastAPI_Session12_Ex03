from model import ShipmentModel
from schema import ShipmentUpdate
from sqlalchemy.orm import Session
def update_shipment_service(db:Session, shipment_id: int, shipment_update: ShipmentUpdate):
    find_shipmet = db.query(ShipmentModel).filter(ShipmentModel.id == shipment_id).first()
    if find_shipmet:
        data_update = shipment_update.model_dump(exclude_unset=True)
        
        for key, value in data_update.items():
            setattr(find_shipmet, key, value)
            
        db.commit()
        
        db.refresh(find_shipmet)
        
        return True  
    return False