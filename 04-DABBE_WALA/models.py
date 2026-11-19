from enum import Enum
from sqlmodel import SQLModel, Field
from datetime import datetime, timezone
from typing import Optional

#OrderStatus Enum -> preparing, picked_up, in_transit, delivered, cancelled
class OrderStatus(str, Enum):
    PREPARING = "preparing"
    PICKED_UP = "picked_up"
    IN_TRANSIT = "in_transit"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"


# Database table for Orders 
# id (primary key), customer_name(str), delivery_address (str), order_status(OrderStatus), items (str), created_at (datetime), updated_at (datetime)
class Orders(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    customer_name: str
    delivery_address: str
    items: str
    order_status: OrderStatus = Field(default=OrderStatus.PREPARING)
    created_at: datetime =Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class OrderCreate(SQLModel):
    customer_name: str
    delivery_address: str
    items: str

class OrderUpdate(SQLModel):
    order_status: Optional[OrderStatus] = None
    delivery_address: Optional[str] = None

class OrderRead(SQLModel):
    id: int
    customer_name: str
    delivery_address: str
    items: str
    order_status: OrderStatus
    created_at: datetime
    updated_at: datetime

class OrderStatusLog(SQLModel):
    order_id: int
    previous_status: str
    new_status: str
    changed_at: datetime
