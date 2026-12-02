from sqlalchemy import Column,Integer,String,Float
from backend.database import Base

class Player(Base):
    __tablename__="players"


    id=Column(Integer,primary_key=True,index=True)
    name=Column(String(100),nullable=False)
    team=Column(String(50),nullable=False)
    runs=Column(Integer,nullable=False)
    wickets=Column(Integer,nullable=False,default=0)
    overs=Column(Float,nullable=False,default=0)
    runs_conceded=Column(Integer,nullable=False,default=0)
    balls_faced=Column(Integer,nullable=False,default=0)
    dismissals=Column(Integer,nullable=False,default=0)
