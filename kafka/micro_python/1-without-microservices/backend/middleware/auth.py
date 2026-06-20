from fastapi import HTTPException

DUMMY_IS_AUTHORIZED = True
DUMMY_USER_ID = "123456"


async def auth_middleware():
    if not DUMMY_IS_AUTHORIZED:
        raise HTTPException(status_code=403, detail="Unauthorized")
    return DUMMY_USER_ID
