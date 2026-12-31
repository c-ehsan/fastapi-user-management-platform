#import libraries and create global variables
from sqlalchemy.orm import sessionmaker 
from sqlalchemy import create_engine 
from sqlalchemy.orm import DeclarativeBase
from dotenv import load_dotenv
import os

#load .env
load_dotenv()
#Base 
class Base(DeclarativeBase):
    pass


class BuildDataBase:

    DATABASE_URL:str=os.getenv("DATABASE_URL")
    
    def __init__(self):
        self.engine=create_engine(self.DATABASE_URL,connect_args={"check_same_thread": False})#sqlite options
        self.sessionlocal=sessionmaker(bind=self.engine,autoflush=False)


    def get_db(self):
        db=self.sessionlocal()
        try:
            yield db

        finally:
            db.close()



# Initialize database
database = BuildDataBase()



