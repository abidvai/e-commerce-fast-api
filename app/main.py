from fastapi import FastAPI
from .database import engine
from .database import Base
from .routers import users, products, orders, order_items, favourites   

Base.metadata.create_all(bind=engine)

app = FastAPI(title="E-commerce API")

app.include_router(users.router)
app.include_router(products.router)
app.include_router(orders.router)
app.include_router(order_items.router)
app.include_router(favourites.router)

@app.get("/")
def root():
    return {"message": "Welcome to the E-commerce API!"}