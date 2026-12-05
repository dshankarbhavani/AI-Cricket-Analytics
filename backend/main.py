from fastapi import FastAPI
from pydantic import BaseModel,Field
from fastapi import Query
from notebooks.create_dataset import players
from backend.database import SessionLocal
from backend.models import Player as PlayerModel
from fastapi import Depends
from backend.database import get_db
from fastapi import FastAPI,Depends,HTTPException
from sqlalchemy import func
from machine_learning.predict import predict_runs
from backend.database import Base, engine
from backend.models import Player
Base.metadata.create_all(bind=engine)
app=FastAPI()

class PlayerCreate(BaseModel):
    name:str =Field(min_length=2,max_length=100)
    team:str =Field(min_length=2,max_length=50)
    runs:int =Field(ge=0)
    wickets:int=Field(default=0,ge=0)
    overs:float=Field(default=0,ge=0)
    runs_conceded:int=Field(default=0,ge=0)
    balls_faced:int=Field(default=0,ge=0)
    dismissals:int=Field(default=0,ge=0)

class PlayerResponse(BaseModel):
     id:int
     name:str
     runs:int
     wickets:int
     overs:float
     runs_conceded:int
     balls_faced:int
     dismissals:int

     class Config:
          from_attributes=True


class PlayerDeleteResponse(BaseModel):
     message:str
     player_id:int


@app.get("/players",response_model=list[PlayerResponse])
def get_players(skip:int=Query(default=0,ge=0), limit:int=Query(default=10,ge=1,le=100),db=Depends(get_db)):
    players=db.query(PlayerModel).offset(skip).limit(limit).all()
    return players


@app.get("/players/search",response_model=list[PlayerResponse])
def search_player(
     name: str | None=None,
     team: str | None=None,
     db=Depends(get_db)
):
     query=db.query(PlayerModel) 

     if name:
          query=query.filter(PlayerModel.name.ilike(f"%{name}%"))

     if team:
          query=query.filter(PlayerModel.team.ilike(f"%{team}%"))

     return query.all()

@app.post("/players",status_code=201,response_model=PlayerResponse)
def add_players(player:PlayerCreate,db=Depends(get_db)):
    db_player=PlayerModel(
        name=player.name,
        team=player.team,
        runs=player.runs,
        wickets=player.wickets,
        overs=player.overs,
        runs_conceded=player.runs_conceded,
        balls_faced=player.balls_faced,
        dismissals=player.dismissals

    )
    db.add(db_player)
    db.commit()
    db.refresh(db_player)
    
    return db_player
        
    

@app.put("/players/{player_id}",status_code=200,response_model=PlayerResponse)
def update_player(player_id:int,new_runs:int,db=Depends(get_db)):
    player=db.query(PlayerModel).filter(PlayerModel.id==player_id).first()
    if not player:
            raise HTTPException(
                 status_code=404,
                 detail="Player not found"
            )
    player.runs=new_runs
    db.commit()
    db.refresh(player)
        
    return player
         

@app.delete("/players/{player_id}",response_model=PlayerDeleteResponse)
def delete_player(player_id:int,db=Depends(get_db)):
    player=db.query(PlayerModel).filter(PlayerModel.id==player_id).first()
    if not player:
        raise HTTPException(
             status_code=404,
             detail="Player not found"
        )
    deleted_id=player.id
    db.delete(player)
    db.commit()

    return{"message":"player deleted successfully",
           "player_id":deleted_id}

@app.get("/analytics/top-scorer")
def top_scorer(db=Depends(get_db)):
     player=db.query(PlayerModel).order_by(PlayerModel.runs.desc()).first()
     if not player:
          raise HTTPException(
               status_code=404,
               detail="No players found"
    
          )
     return{
          "top_scorer":player.name,
          "runs":player.runs
     }

@app.get("/analytics/team_runs")
def team_runs(db=Depends(get_db)):
     result=db.query(PlayerModel.team,
                     func.sum(PlayerModel.runs).label("total_runs")).group_by(PlayerModel.team).all()
     return [
          {
               "team": row[0],
               "team_runs":row[1]
          }
          for row in result
     ]

@app.get("/analytics/higest_score_team")
def higest_score_team(db=Depends(get_db)):
    result=db.query(PlayerModel.team,
                    func.sum(PlayerModel.runs).label("total-runs")
     ).group_by(PlayerModel.team).order_by(
               func.sum(PlayerModel.runs).desc()
     ).first()

    if not result:
         raise HTTPException(status_code=404,detail="No team found")
    return{
           "team":result[0],
           "total_runs":result[1]   
     }

@app.get("/analytics/top_wickets_taker")
def top_wickets_taker(db=Depends(get_db)):
     player=db.query(PlayerModel).order_by(PlayerModel.wickets.desc()
     ).first()

     if not player:
          raise HTTPException(status_code=404,detail="No players found")

     return{
          "top_wickets_taker":player.name,
          "team":player.team,
          "wickets":player.wickets
     }    
@app.get("/analytics/bowling-economy")
def bowling_economy(db=Depends(get_db)):
     players=db.query(PlayerModel).filter(PlayerModel.overs > 0).all()

     return[
          {
               "player":player.name,
               "team":player.team,
               "economy":round(player.runs_conceded/player.runs,2)
          }
          for player in players
     ]

@app.get("/analytics/best-bowling")
def best_bowling(db=Depends(get_db)):
     players=db.query(PlayerModel).filter(PlayerModel.overs >0
     ).order_by(
          PlayerModel.wickets.desc(),
           PlayerModel.runs_conceded.asc()
     ).first()

     if not players:
          raise HTTPException(status_code=404,detail="No bowling records found")

     return{
          "player":players.name,
          "team":players.team,
          "wickets":players.wickets,
          "runs_conceded":players.runs_conceded

     } 


@app.get("/analytics/player-performance")
def player_performance(db=Depends(get_db)):
     players=db.query(PlayerModel).all()

     return[
          {
               "name":player.name,
               "team":player.team,
               "runs":player.runs,
               "overs":player.overs,
               "wickets":player.wickets,
               "runs_conceded":player.runs_conceded,
               "economy":round(player.runs_conceded/player.overs,2
               )if player.overs>0 else 0
          }
          for player in players
     ]        


     # TEAM PERFORMANCE API

@app.get("/analytics/team-performance")
def team_performance(db=Depends(get_db)):
     result=db.query(
     PlayerModel.team,
     func.sum(PlayerModel.runs).label("total_runs"),
     func.sum(PlayerModel.wickets).label("total_wickets"),
     func.count(PlayerModel.id).label("total_players")
     ).group_by(PlayerModel.team).all()

     return[
          {
               "team":row[0],
               "total_runs":row[1],
               "total_wiclets":row[2],
               "total_players":row[3]
          }
          for row in result
     ]    

@app.get("/analytics/team-top-score")
def team_top_score(db=Depends(get_db)):
     players=db.query(PlayerModel).order_by(PlayerModel.team,PlayerModel.runs.asc()).all()

     team_top={}

     for player in players:
          if player.team not in team_top:
               team_top[player.team]={
                    "player":player.name,
                    "runs":player.runs
               }
     return team_top    

@app.get("/analytics/player-rankings")
def player_rankings(db=Depends(get_db)):
     players=db.query(PlayerModel).order_by(PlayerModel.runs.desc()).all()
     return[
          {
               "rank":index+1,
               "player":player.name,
               "team":player.team,
               "runs":player.runs
          }
          for index, player in enumerate(players)
     ]
@app.get("/analytics/all-rounders")
def all_rounders(db=Depends(get_db)):
     players=db.query(PlayerModel).filter(
          PlayerModel.runs>0,
          PlayerModel.wickets>0
     ).order_by(
          PlayerModel.runs.desc(),
          PlayerModel.wickets.desc()
     ).all()

     return[
          {
               "player":player.name,
               "team":player.team,
               "runs":player.runs,
               "wickets":player.wickets
          }
          for player in players
     ]

@app.get("/analytics/batting-statistics")
def batting_statistics(db=Depends(get_db)):
     players=db.query(PlayerModel).all()

     return[
          {
               "name":player.name,
               "team":player.team,
               "runs":player.runs,
               "batting_average":round(player.runs/player.dismissals,2
               )if player.dismissals > 0 else 0,
               "strike_rate":round((player.runs/player.balls_faced)*100,2
               )if player.balls_faced >0 else 0,

          }
          for player in players
     ]

@app.get("/predict-runs")
def predict_player_runs(
     wickets:int,
     balls:int,
     overs:float
 ):
     predicted_runs=predict_runs(wickets,balls,overs)

     return{
          "wickets":wickets,
          "balls":balls,
          "overs":overs,
          "predicted_runs":predicted_runs
     }