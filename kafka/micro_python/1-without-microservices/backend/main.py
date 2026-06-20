import os
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import List

from db import pay, create_order, send_email, log_analytics
from middleware.auth import auth_middleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class CartItem(BaseModel):
    id: int
    name: str
    price: float
    image: str
    description: str


class OrderRequest(BaseModel):
    cart: List[CartItem]


@app.post("/order")
async def place_order(body: OrderRequest, user_id: str = Depends(auth_middleware)):
    cart = body.cart

    payment_result = await pay(cart, user_id)
    await log_analytics({"cart": [item.model_dump() for item in cart], "userId": user_id}, "Payment successful")

    order_id = await create_order(cart, user_id)
    await log_analytics({"orderId": order_id, "userId": user_id}, "Order created")

    email_result = await send_email(order_id, user_id)
    await log_analytics({"orderId": order_id, "userId": user_id, "emailResult": email_result}, "Email sent")

    return {"orderId": order_id, "paymentResult": payment_result, "emailResult": email_result}


# Serve the Next.js static export — mount after API routes so /order takes priority
_frontend_out = os.path.join(os.path.dirname(__file__), "..", "frontend", "out")
if os.path.isdir(_frontend_out):
    app.mount("/", StaticFiles(directory=_frontend_out, html=True), name="frontend")
