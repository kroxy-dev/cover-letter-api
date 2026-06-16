from groq import Groq
from database import engine,SessionLocal,Base
from schemas import ApplicationResponse,ApplicationCreate
from sqlalchemy.orm import Session
import os
from models import Application
from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI, Depends, HTTPException
Base.metadata.create_all(bind=engine)
app=FastAPI()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def get_db():
    db=SessionLocal()
    try:
        yield (db)
    finally:
        db.close()

@app.get("/health")
def health_check():
    return{'status':'ok'}

@app.post("/applications")
def add_application(data: ApplicationCreate,db: Session =Depends(get_db)):

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": "You are a professional cover letter writer."},
            {"role": "user", "content": f"Write a cover letter for {data.job_title} at {data.company}. Background: {data.background}"}
            ]
        )

    cover_letter = response.choices[0].message.content
    new_app=Application(**data.model_dump(),cover=cover_letter)
    db.add(new_app)
    db.commit()
    db.refresh(new_app)
    return (new_app)

@app.get("/applications")
def get_all_apps(db:Session=Depends(get_db)):
    return (db.query(Application).all())

@app.delete("/applications/{id}")
def delete_app(id:int ,db:Session=Depends(get_db)):
    app=db.query(Application).filter(Application.id==id).first()
    if app is None:
        raise HTTPException(status_code=404,detail='Application not found' )
    db.delete(app)
    db.commit()
    return {"status":"deleted"}

@app.put("/applications/{id}")
def update_app(data:ApplicationCreate,id:int,db:Session=Depends(get_db)):
    app=db.query(Application).filter(Application.id==id).first()
    if app is None:
        raise HTTPException(status_code=404,detail='Application not found' )
    app.company=data.company
    app.job_title=data.job_title
    app.background=data.background
    db.commit()
    db.refresh(app)
    return app 
    

    