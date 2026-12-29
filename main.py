from fastapi import FastAPI
from pydantic import BaseModel

from database import Base, SessionLocal, engine
from models import Item

app = FastAPI()
Base.metadata.create_all(engine)


class ItemInput(BaseModel):
    name: str
    price: float
    quantity: int


@app.post("/items/")
def create_item(data: ItemInput):
    with SessionLocal() as db:
        item = Item(name=data.name, price=data.price, quantity=data.quantity)
        db.add(item)
        db.commit()
        # Read back the ID that SQLite assigned.
        db.refresh(item)
        return item


@app.get("/items/{item_id}")
def get_item(item_id: int):
    with SessionLocal() as db:
        item = db.get(Item, item_id)
        if item is None:
            return {"error": "Item not found"}
        return item


@app.put("/items/{item_id}")
def update_item(item_id: int, data: ItemInput):
    with SessionLocal() as db:
        item = db.get(Item, item_id)
        if item is None:
            return {"error": "Item not found"}
        item.name = data.name
        item.price = data.price
        item.quantity = data.quantity
        db.commit()
        db.refresh(item)
        return item


@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    with SessionLocal() as db:
        item = db.get(Item, item_id)
        if item is None:
            return {"error": "Item not found"}
        db.delete(item)
        db.commit()
        return {"message": "Item deleted successfully"}
