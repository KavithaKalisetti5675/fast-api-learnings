from datetime import datetime, date
from fastapi import APIRouter, Depends, Query
from models import OrderCreate, Order, OrderStatus
from sqlmodel import Session, select
from database import get_session

router = APIRouter(
    prefix="/orders",
    tags=["orders"],
    )

@router.post("/", response_model=Order)
async def create_order(order: OrderCreate, session: Session = Depends(get_session)):
    """Create a new order"""
    db_order = Order(**order.model_dump())
    session.add(db_order)
    session.commit()
    session.refresh(db_order)
    return db_order


#multi-parameter filtering
@router.get("/", response_model=list[Order])
def list_orders(
    status: OrderStatus | None = Query(default = None, description = "order status"),
    created_date: date | None = Query(default=None, description="order created date"),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    session: Session = Depends(get_session)
):
    query = select(Order)

    if status:
        query = query.where(Order.status == status)

    if created_date:
        start = datetime.combine(created_date, datetime.min.time())
        end = datetime.combine(created_date, datetime.max.time())
        query = query.where(Order.created_at >= start, Order.created_at <= end)

    query = query.offset(skip).limit(limit)

    return session.exec(query).all()


