from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.order import Order
from app.models.cart import CartItem
from app.schemas.order import OrderResponse

router = APIRouter(prefix="/order", tags=["order"])

@router.post("/create")
def create_order(user_id: int, db: Session = Depends(get_db)):

    cart_items = db.query(CartItem).filter(CartItem.user_id == user_id).all()

    total = sum([item.quantity * 10 for item in cart_items])

    order = Order(user_id=user_id, total_price=total)

    db.add(order)
    db.commit()

    return order

@router.post("/create", response_model=OrderResponse)
def create_order(user_id: int, db: Session = Depends(get_db)):
    cart_items = db.query(CartItem).filter(CartItem.user_id == user_id).all()

    if not cart_items:
        raise HTTPException(status_code=400, detail="Cart is empty")

    total = sum([item.quantity * 10 for item in cart_items])  
    order = Order(user_id=user_id, total_price=total)

    db.add(order)
    db.commit()
    db.refresh(order)  

    return order

@router.get("/", response_model=list[OrderResponse])
def get_all_orders(db: Session = Depends(get_db)):
    orders = db.query(Order).all()
    return orders

@router.get("/{order_id}", response_model=OrderResponse)
def get_order_by_id(order_id: int, db: Session = Depends(get_db)):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order