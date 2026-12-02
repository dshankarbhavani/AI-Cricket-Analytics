from sqlalchemy import create_engine,text
from sqlalchemy.orm  import declarative_base,sessionmaker
Base=declarative_base()
DATABASE_URL="mysql+pymysql://root:Shankar007@localhost:3306/cricket_analytics"
engine=create_engine(DATABASE_URL)

SessionLocal=sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
def  get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()    

with engine.connect() as connection:
    print("My sql conneted succesfully")
