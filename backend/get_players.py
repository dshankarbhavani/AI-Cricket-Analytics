from backend.database import SessionLocal
from backend.models import Player
db=SessionLocal()
players=db.query(Player).all()
for player in players:
    print(player.id,player.name,player.runs)
db.close()