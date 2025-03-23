from sqlalchemy import create_engine, inspect, MetaData
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)
session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
inspector = inspect(engine)

def get_db_session():
    db = session()
    try:
        yield db
    finally:
        db.close()