from sqlmodel import SQLModel, Session, create_engine

DATABASE_URL = "sqlite:///rangmanch.db"
engine = create_engine(DATABASE_URL, echo=True)

def create_tables():
    """Create all tables defined by SQLModel class"""
    SQLModel.metadata.create_all(engine)


def get_session():
    """Dependency the provides a database session per request"""
    # session = Session(engine)
    # session.add(Review)

    with Session(engine) as session:
        yield session
