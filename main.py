from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models, schemas, workflow
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Internal Operations Workflow App")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ---------------- USERS ----------------
@app.post("/users")
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = models.User(name=user.name, role=user.role)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


# ---------------- REQUESTS ----------------
@app.post("/requests")
def create_request(req: schemas.RequestCreate, db: Session = Depends(get_db)):
    request = models.Request(
        title=req.title,
        description=req.description,
        created_by=req.user_id
    )
    db.add(request)
    db.commit()
    db.refresh(request)
    return request


@app.post("/requests/{request_id}/transition")
def change_state(
    request_id: int,
    payload: schemas.StateChange,
    db: Session = Depends(get_db)
):
    req = db.query(models.Request).filter(models.Request.id == request_id).first()
    if not req:
        raise HTTPException(404, "Request not found")

    new_state = models.RequestState(payload.new_state)

    if not workflow.is_valid_transition(req.state, new_state):
        raise HTTPException(400, "Invalid state transition")

    req.state = new_state
    db.commit()
    return {"message": "State updated", "new_state": req.state}


# ---------------- DASHBOARD ----------------
@app.get("/dashboard")
def dashboard(db: Session = Depends(get_db)):
    return {
        "draft": db.query(models.Request).filter(models.Request.state == "draft").count(),
        "review": db.query(models.Request).filter(models.Request.state == "review").count(),
        "approved": db.query(models.Request).filter(models.Request.state == "approved").count(),
        "completed": db.query(models.Request).filter(models.Request.state == "completed").count(),
    }
