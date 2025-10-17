from fastapi import HTTPException, status
from sqlalchemy.orm import Session


from .repository import ItemRepository


class ItemService:
    def __init__(self, db: Session):
        self.repo = ItemRepository(db)


    def list(self):
        return self.repo.list()


    def get(self, item_id: int):
        item = self.repo.get(item_id)
        if not item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
        return item


    def create(self, name: str, description: str | None):
        if self.repo.get_by_name(name):
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Item name already exists")
        return self.repo.create(name, description)


    def update(self, item_id: int, *, name: str | None, description: str | None):
        item = self.get(item_id)
        # Enforce unique name if changing
        if name is not None and name != item.name and self.repo.get_by_name(name):
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Item name already exists")
        return self.repo.update(item, name=name, description=description)


    def delete(self, item_id: int):
        item = self.get(item_id)
        self.repo.delete(item)
        return {"ok": True}