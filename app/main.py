import uvicorn
from typing import Union
from fastapi import FastAPI
from router import client_query

app = FastAPI()

app.include_router(client_query.router)


@app.get("/")
def read_root():
    return {"Hello": "App tested successfully!"}


if __name__ == "__main__":
    print("FAST API Uvicorn Application Powered by `Abir Hosen`")
    uvicorn.run("main:app", host="127.0.0.1", port=8080, reload=True)