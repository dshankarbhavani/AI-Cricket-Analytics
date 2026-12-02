import pandas as pd
import numpy as np
from notebooks.create_dataset import players

# Convert players into DataFrame
df=pd.DataFrame(players)
runs=df["runs"].to_numpy()
balls=df["balls"].to_numpy()
print("Runs:",runs)
print("Balls:",balls)
df["strike_rate"]=np.where(
    balls >0,
    (runs/np.where(balls > 0, balls, 1))*100,0
)
df["strike_rate"]=np.round(df["strike_rate"],2)
print(df.head())


print(df.sort_values(by="runs",ascending=False).head(5)[["name","team","runs"]])
df[["overs","wickets","runs_conceded"]]=df[["overs","wickets","runs_conceded"]].fillna(0)
print(df.isnull().sum())
print(df.isnull().sum().sum())


#  Calculate team average
team_average=df.groupby("team",as_index=False)["runs"].mean()
print(team_average)

#  Team statistics
team_status=df.groupby("team").agg(
    total_runs=("runs","sum"),
    average_runs=("runs","mean"),
    highest_run=("runs","max"),
    lowest_run=("runs","min"),
    player_count=("runs","count")
)

print(team_status)
print(df.columns)
print(df.shape)

