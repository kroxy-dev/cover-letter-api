from database import Base
from sqlalchemy import Column,Integer,String

class Application(Base):
    __tablename__="applications"
    id = Column (Integer ,primary_key=True ,index=True)
    job_title=Column(String)
    company = Column(String)
    background=Column(String)
    cover=Column(String)
    