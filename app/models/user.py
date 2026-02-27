from sqlalchemy import Column, Integer, String, Boolean, Enum
from app.database import Base
import enum

class UserRole(str, enum.Enum):
    customer = "customer"
    admin = "admin"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, nullable=True)
    phone = Column(String, unique=True, nullable=True)
    password = Column(String, nullable=False)
    referral_code = Column(String, unique=True)
    referred_by = Column(String, nullable=True)
    role = Column(Enum(UserRole), default=UserRole.customer)
    is_verified = Column(Boolean, default=False)