from fastapi.responses import JSONResponse

async def generate_reply():
    try:
        return JSONResponse(content={"isOk": True, "message": "Successful!", "result": "This is result"}, status_code=201)
    except Exception as e:
        return JSONResponse(content= {"isOk": False, "message": "Failed!",  "result": {}}, status_code=400)
