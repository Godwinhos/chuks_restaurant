from fastapi import FastAPI
from app.database import Base, engine
from app.routes import auth, product, otp,order,login,cart
app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(product.router)
app.include_router(otp.router)
app.include_router(order.router)
app.include_router(cart.router)
app.include_router(login.router)

