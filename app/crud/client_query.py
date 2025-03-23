from fastapi.responses import JSONResponse
from schema import client_query as schema
from model.messages import Message
from utils.common import orm_to_json
from utils.database import get_db_session

async def generate_reply(query: schema.ClientMessage):
    try:
        session = next(get_db_session())

        q_message= Message(**query.dict())
        session.add(q_message)
        reply = {"text" : "This is answer of " + query.text}
        a_message= Message(**reply)
        session.add(a_message)
        session.commit()
        session.refresh(q_message)
        session.refresh(a_message)

        response = {
            "question": q_message.to_dict(),
            "answer": a_message.to_dict()
        }
        return JSONResponse(content={"isOk": True, "message": "Successful!", "result": response}, status_code=201)
    except Exception as e:
        return JSONResponse(content= {"isOk": False, "message": "Failed!", "result": str(e)}, status_code=400)
