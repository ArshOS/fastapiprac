
'''
    pydentic is used for data validation.
    After importing the BaseModel, inherit it in the models. e.g, here import it in Product. Now. no need to create constructor.
'''
from pydantic import BaseModel

class Product(BaseModel):
    id: int
    name: str
    description: str
    price: int
    quantity: int

