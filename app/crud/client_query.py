from fastapi.responses import JSONResponse
from schema import client_query as schema

async def generate_reply(query: schema.ClientQuery):
    try:
        response = {
            "question": query.question,
            "answer": "This is answer"
        }
        return JSONResponse(content={"isOk": True, "message": "Successful!", "result": response}, status_code=201)
    except Exception as e:
        return JSONResponse(content= {"isOk": False, "message": "Failed!",  "result": e}, status_code=400)
