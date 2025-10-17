from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session


from app.db.session import get_db
from .schemas import ItemCreate, ItemRead, ItemUpdate
from .service import ItemService


router = APIRouter(prefix="/items", tags=["items"])


@router.get("/", response_model=List[ItemRead])
def list_items(db: Session = Depends(get_db)):
    return ItemService(db).list()


@router.post("/", response_model=ItemRead, status_code=201)
def create_item(payload: ItemCreate, db: Session = Depends(get_db)):
    return ItemService(db).create(payload.name, payload.description)


@router.get("/{item_id}", response_model=ItemRead)
def get_item(item_id: int, db: Session = Depends(get_db)):
    return ItemService(db).get(item_id)


@router.put("/{item_id}", response_model=ItemRead)
def update_item(item_id: int, payload: ItemUpdate, db: Session = Depends(get_db)):
    return ItemService(db).update(item_id, name=payload.name, description=payload.description)


@router.delete("/{item_id}")
def delete_item(item_id: int, db: Session = Depends(get_db)):
    return ItemService(db).delete(item_id)