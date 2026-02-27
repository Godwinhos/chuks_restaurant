from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.otp import OTP
from app.models.user import User
from datetime import datetime

router = APIRouter(prefix="/otp", tags=["otp"])

@router.post("/verify")
def verify(email: str, otp: str, db: Session = Depends(get_db)):

    user = db.query(User).filter(User.email == email).first()

    otp_record = db.query(OTP).filter(
        OTP.user_id == user.id,
        OTP.code == otp
    ).first()

    if not otp_record or otp_record.expires_at < datetime.utcnow():
        raise HTTPException(status_code=400, detail="Invalid OTP")

    user.is_verified = True
    db.commit()

    return {"message": "Account verified"}