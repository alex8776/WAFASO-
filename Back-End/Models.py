from sqlalchemy import Column, Integer, String
from db import Base 

class Users(Base):
    __tablename__="users"
    idUser = Column(Integer,primary_key=True, index=True, unique=True, autoincrement=True)
    nom = Column(String(10), unique=True, index=True)
    passw = Column(String(16))
    country = Column(String(25), index=True)
    sexe = Column(String(10), index=True)

