from backend.database import SessionLocal
from backend.models import Player
db=SessionLocal()
player=Player(
    name="Virat",
    team="RCB",
    runs=120
)
db.add(player)
db.commit()
db.close()

print("player insterd succesfully")