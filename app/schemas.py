from pydantic import BaseModel


class ProductBaseSchema(BaseModel):
    name: str
    barcode: int
    description: str
    price: float
    quantity: int


class ProductResponstSchema(ProductBaseSchema):
    id: int
