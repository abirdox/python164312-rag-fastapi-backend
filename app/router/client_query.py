from fastapi import APIRouter
from fastapi.responses import JSONResponse
from crud import client_query

router = APIRouter(prefix="/client-query")

@router.get("")
async def generate_reply():
    try:
        response = await client_query.generate_reply()
        return response
    except:
        return JSONResponse(content={"isOk": False, "message": "Failed",  "result": []}, status_code=400)

