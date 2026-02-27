from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.security.security import verify_password,create_access_token
from fastapi import HTTPException,status

router = APIRouter(prefix="/login", tags=["login"])

@router.post("/login")
def login(email: str, password: str, db: Session = Depends(get_db)):

    user = db.query(User).filter(User.email == email).first()

    if not user or not verify_password(password, user.password):
        raise HTTPException(status_code=400, detail="Invalid credentials")

    if not user.is_verified:
        raise HTTPException(status_code=400, detail="Verify account first")

    token = create_access_token({"sub": str(user.id)})

    return {"access_token": token}
