from sqlmodel import SQLModel, Session, create_engine
from models import Review
DATABASE_URL = "sqllite:///rangmanch.db"
engine = create_engine(DATABASE_URL, echo=True)

def create_tables():
    """Create all tables defined by SQLModel class"""
    SQLModel.metadata.create_all(engine)


def create_session():
    """Dependency the provides a database session per request"""
    # session = Session(engine)
    # session.add(Review)

    with Session(engine) as session:
        yield session
