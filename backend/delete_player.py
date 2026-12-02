from backend.database import SessionLocal
from backend.models import Player
db=SessionLocal()
player=db.query(Player).filter(Player.name=="Virat").first()

if player:
    db.delete(player)
    db.commit()
    print("player deleted successfully")
else:
    print("player not found")
    db.close()    