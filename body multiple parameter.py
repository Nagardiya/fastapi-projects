from fastapi import FastAPI, Path, Query
from pydantic import BaseModel

app = FastAPI()

class Product(BaseModel):
    name: str
    price: float

@app.put("/items/{item_id}")
def update_item(
    item_id: int = Path(..., gt=0),
    q: str | None = Query(None),
    product: Product | None = None
):
    return {
        "item_id": item_id,
        "query": q,
        "product": product
    }
