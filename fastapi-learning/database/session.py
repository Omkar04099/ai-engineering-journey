from sqlalchemy.orm import sessionmaker
from database.engine import engine, test_engine

SessionLocal = sessionmaker(bind = engine)

TestSessionLocal = sessionmaker(bind=test_engine)