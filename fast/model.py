from pydantic import BaseModel
from datetime import datetime
from pydantic import BaseModel, field_validator
import pytz

class Product(BaseModel):
    id: int
    name: str
    description: str
    created_at: datetime

    @field_validator('created_at')
    def date_seriliazation(cls, value: datetime):
        custom_date = value.astimezone(pytz.timezone("Asia/Kolkata"))
        return custom_date


class UserProfile(BaseModel):
    id:int
    name: str
    email: str
    age: int
    phone: int

    


