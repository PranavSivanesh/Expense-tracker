import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

#Load variables from .env into the environment
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

#the engine being the connected to postgres
engine = create_engine(DATABASE_URL)

#each time we call it, we get a new "conversation" with the db
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

#class every table will inherit from
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()