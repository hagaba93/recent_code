import asyncio
import uuid


async def pay(cart, user_id):
    await asyncio.sleep(3)
    return "success"


async def create_order(cart, user_id):
    order_id = str(uuid.uuid4())
    await asyncio.sleep(3)
    return order_id


async def send_email(order_id, user_id):
    await asyncio.sleep(3)
    return "success"


async def log_analytics(data, message):
    await asyncio.sleep(1)
    print(f"Analytics log created: {message}")
    return "success"
