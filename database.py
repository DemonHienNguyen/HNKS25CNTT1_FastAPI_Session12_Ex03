from fastapi import Depends
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, Session, sessionmaker
from typing import Annotated

DATABASE_URL = "mysql+pymysql://root:12345678@127.0.0.1:3306/demon"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autoflush=False, autocommit = False, bind=engine)

Base =  declarative_base()
def get_db():
    db = SessionLocal()
    try:
        yield db
    # except:
    #     db.rollback()
    finally:
        db.close()
Base.metadata.create_all(bind=engine)
data_base = Annotated[Session, Depends(get_db)]