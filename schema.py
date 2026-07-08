from pydantic import BaseModel, ConfigDict
class ShipmentUpdate(BaseModel):
    receiver_name: str
    delivery_address: str
    
    model_config = ConfigDict(
        from_attributes=True
    )