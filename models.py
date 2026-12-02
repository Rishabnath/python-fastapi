from pydantic import BaseModel, ConfigDict


class ProductSchema(BaseModel):
    id: int
    name: str
    description: str | None = None
    price: float
    quantity: int

    model_config = ConfigDict(from_attributes=True)