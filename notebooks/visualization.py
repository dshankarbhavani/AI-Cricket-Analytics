import pandas as pd
import matplotlib.pyplot as plt
from notebooks.create_dataset import players

df=pd.DataFrame(players)
team_runs=df.groupby("team")["runs"].sum()
teams=team_runs.index
runs=team_runs.values
colors=["green","yellow","red","blue","purple","orange"]
plt.figure(figsize=(12,8))
plt.pie(runs,labels=teams,colors=colors,autopct="%1.1f%%",startangle=90,shadow=True)
plt.title("Team Runs Contribution")
plt.show()
