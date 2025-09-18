from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from Models import Users
from db import SessionLocal

class userInscription(BaseModel):
    nom : str
    passw : str
    country : str
    sexe : str


router = APIRouter(tags=["user"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/inscription")
def inscription(user: userInscription, db: Session = Depends(get_db)):
   new_user = Users(nom=user.nom, passw=user.passw, country=user.country, sexe=user.sexe)
   db.add(new_user)
   db.commit()
   db.refresh(new_user)
   return {"username": new_user.nom, "message": "Utilisateur créé !"}
   #print("Nouvelle inscription :", user)
   #return{"nom":user.nom ,"message":"Compt créé !"}