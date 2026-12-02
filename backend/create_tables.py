from backend.database import Base,engine
from backend.models import Player

Base.metadata.create_all(bind=engine)
print("tables created successfully")
