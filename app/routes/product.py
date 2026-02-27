from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.product import Product

router = APIRouter(prefix="/products", tags=["products"])

@router.post("/")
def create_product(name: str, price: float, db: Session = Depends(get_db)):
    product = Product(name=name, price=price)
    db.add(product)
    db.commit()
    return product

@router.get("/")
def get_products(db: Session = Depends(get_db)):
    return db.query(Product).filter(Product.is_available == True).all()