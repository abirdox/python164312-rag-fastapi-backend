from fastapi import APIRouter
from fastapi.responses import JSONResponse
from crud import client_query
from schema import client_query as schema

router = APIRouter(prefix="/client-query")

@router.post("")
async def generate_reply(query: schema.ClientMessage):
    try:
        response = await client_query.generate_reply(query)
        return response
    except Exception as e:
        return JSONResponse(content={"isOk": False, "message": "Failed",  "result": e}, status_code=400)

