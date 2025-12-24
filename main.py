
from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from typing import List, Dict
from sqlalchemy import create_engine, Column, String, Float
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from fastapi.security import HTTPBasic, HTTPBasicCredentials
import secrets

app = FastAPI(title="Expense Sharing App (Final)")

# ---------- AUTH ----------
security = HTTPBasic()
users_auth = {"admin": "password"}  # demo auth

def get_current_user(credentials: HTTPBasicCredentials = Depends(security)):
    correct = secrets.compare_digest(credentials.password, users_auth.get(credentials.username, ""))
    if not correct:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return credentials.username

# ---------- DB ----------
engine = create_engine("sqlite:///expense.db", connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class Balance(Base):
    __tablename__ = "balances"
    group_id = Column(String, primary_key=True)
    user_id = Column(String, primary_key=True)
    amount = Column(Float, default=0)

Base.metadata.create_all(bind=engine)

# ---------- MODELS ----------
class Group(BaseModel):
    group_id: str
    members: List[str]

class Expense(BaseModel):
    group_id: str
    paid_by: str
    amount: float
    currency: str
    split_type: str
    splits: Dict[str, float] = {}

# ---------- HELPERS ----------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def apply_balance(db: Session, group_id, from_user, to_user, amt):
    for user, delta in [(from_user, -amt), (to_user, amt)]:
        bal = db.query(Balance).filter_by(group_id=group_id, user_id=user).first()
        if not bal:
            bal = Balance(group_id=group_id, user_id=user, amount=0)
            db.add(bal)
        bal.amount += delta
    db.commit()

# ---------- ENDPOINTS ----------
@app.post("/group")
def create_group(g: Group, db: Session = Depends(get_db), user=Depends(get_current_user)):
    for m in g.members:
        if not db.query(Balance).filter_by(group_id=g.group_id, user_id=m).first():
            db.add(Balance(group_id=g.group_id, user_id=m, amount=0))
    db.commit()
    return {"status": "group created"}

@app.post("/expense")
def add_expense(e: Expense, db: Session = Depends(get_db), user=Depends(get_current_user)):
    members = [b.user_id for b in db.query(Balance).filter_by(group_id=e.group_id).all()]
    if e.split_type == "equal":
        share = round(e.amount / len(members), 2)
        for m in members:
            if m != e.paid_by:
                apply_balance(db, e.group_id, m, e.paid_by, share)
    elif e.split_type == "exact":
        for m, amt in e.splits.items():
            if m != e.paid_by:
                apply_balance(db, e.group_id, m, e.paid_by, amt)
    elif e.split_type == "percent":
        for m, pct in e.splits.items():
            amt = round(e.amount * pct / 100, 2)
            if m != e.paid_by:
                apply_balance(db, e.group_id, m, e.paid_by, amt)
    return {"status": "expense added", "currency": e.currency}

@app.get("/balances/{group_id}/{user_id}")
def user_balance(group_id: str, user_id: str, db: Session = Depends(get_db), user=Depends(get_current_user)):
    bal = db.query(Balance).filter_by(group_id=group_id, user_id=user_id).first()
    if not bal:
        raise HTTPException(404, "Not found")
    return {
        "you_owe": abs(bal.amount) if bal.amount < 0 else 0,
        "owed_to_you": bal.amount if bal.amount > 0 else 0
    }
