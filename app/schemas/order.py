from pydantic import BaseModel
from typing import List
from datetime import datetime

class OrderResponse(BaseModel):
    id: int
    user_id: int
    total_price: float

    class Config:
        orm_mode = True