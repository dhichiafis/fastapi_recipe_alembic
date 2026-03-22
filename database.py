from sqlalchemy.orm import sessionmaker,declarative_base

Base=declarative_base()
from sqlalchemy import create_engine


db_url="sqlite:///second.db"


engine=create_engine(db_url)


SessionFactory=sessionmaker(bind=engine,autoflush=False,autocommit=False)



def connect():
    db=SessionFactory()
    try:
        yield db 
    finally:
        db.close()

