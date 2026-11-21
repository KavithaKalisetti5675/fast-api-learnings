from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from models.user import UserRead, UserCreate, User
from database import get_session
from auth import verify_api_key

router = APIRouter(prefix="/users",tags=["users"])

@router.post("/", response_model=UserRead)
def register_user(
    user:UserCreate, 
    session: Session = Depends(get_session), 
    _x_api_key: str = Depends(verify_api_key)
    ):
    existing_user = session.exec(select(User).where(User.email == user.email)).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="User already registered")

    db_user = User.model_validate(user)
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user


@router.get("/", response_model=list[UserRead])
def list_users(session: Session = Depends(get_session)):
    users = session.exec(select(User)).all()
    return users