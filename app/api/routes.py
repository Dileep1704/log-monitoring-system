from fastapi import APIRouter, HTTPException, Depends
from app.db.database import SessionLocal
from app.models.log_model import Log
from app.models.user_model import User
from app.services.parser import parse_log
from app.services.anomaly import detect_anomalies
from app.core.auth import hash_password, verify_password, create_token
from app.core.security import get_current_user

router = APIRouter()


# =========================
# 🔐 AUTH ROUTES
# =========================

@router.post("/register")
def register(username: str, password: str):
    db = SessionLocal()

    existing = db.query(User).filter(User.username == username).first()
    if existing:
        raise HTTPException(status_code=400, detail="User already exists")

    user = User(
        username=username,
        password=hash_password(password)
    )

    db.add(user)
    db.commit()

    return {"message": "User registered successfully"}


@router.post("/login")
def login(username: str, password: str):
    db = SessionLocal()

    user = db.query(User).filter(User.username == username).first()

    if not user or not verify_password(password, user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_token({"sub": user.username})

    return {"access_token": token}


# =========================
# 📌 ANALYZE (PROTECTED)
# =========================
@router.get("/analyze")
def analyze_logs(current_user=Depends(get_current_user)):
    db = SessionLocal()

    try:
        logs = parse_log("logs/sample.log")

        for log in logs:
            db.add(Log(level=log["level"], message=log["message"]))

        db.commit()

        errors = [log for log in logs if log["level"] == "ERROR"]
        anomaly = detect_anomalies(logs)

        return {
            "user": current_user["sub"],
            "total_logs": len(logs),
            "error_count": len(errors),
            "anomaly": anomaly
        }

    finally:
        db.close()


# =========================
# 📌 GET LOGS (PROTECTED)
# =========================
@router.get("/logs")
def get_logs(current_user=Depends(get_current_user)):
    db = SessionLocal()

    logs = db.query(Log).all()

    return [
        {
            "id": log.id,
            "level": log.level,
            "message": log.message
        }
        for log in logs
    ]