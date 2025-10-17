from typing import Sequence
from sqlalchemy import select
from sqlalchemy.orm import Session


from .models import Item


class ItemRepository:
    def __init__(self, db: Session):
        self.db = db


    def list(self) -> Sequence[Item]:
        return self.db.scalars(select(Item).order_by(Item.id)).all()


    def get(self, item_id: int) -> Item | None:
        return self.db.get(Item, item_id)


    def get_by_name(self, name: str) -> Item | None:
        stmt = select(Item).where(Item.name == name)
        return self.db.scalars(stmt).first()


    def create(self, name: str, description: str | None) -> Item:
        item = Item(name=name, description=description)
        self.db.add(item)
        self.db.commit()
        self.db.refresh(item)
        return item


    def update(self, item: Item, *, name: str | None = None, description: str | None = None) -> Item:
        if name is not None:
            item.name = name
        if description is not None:
            item.description = description
        self.db.commit()
        self.db.refresh(item)
        return item


    def delete(self, item: Item) -> None:
        self.db.delete(item)
        self.db.commit()