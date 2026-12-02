from backend.database import SessionLocal
from backend.models import Player
db=SessionLocal()

player=db.query(Player).filter(Player.name=="Virat").first()

if player:
    player.runs=150
    db.commit()
    print("Player update succesufully")
else:
    print("Player not found")
db.close()
