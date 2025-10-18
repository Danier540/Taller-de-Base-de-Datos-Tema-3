from db import Base
from sqlalchemy import Integer,Column, String


class Book(Base):
    __tablename__= "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    description = Column(String)
    author = Column(String)
    year = Column(Integer)