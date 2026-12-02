def show_team_total_runs(players):
    team_runs={}
    for player in players:
        team=player['team']
        if team not in team_runs:
            team_runs[team]=0
        team_runs[team]+=player['runs']
    for team, runs in team_runs.items():
        print(f"{team}: {runs} runs")

def show_top_team(players):
    team_runs={}
    for player in players:
        team=player['team']
        if team not in team_runs:
            team_runs[team]=0
        team_runs[team]+=player['runs']
    top_team=max(team_runs,key=team_runs.get)
    print(f"Top Team: {top_team} with {team_runs[top_team]} runs")

def show_team_comparison(players):
    team_runs={}
    for player in players:
        team=player['team']
        if team not in team_runs:
            team_runs[team]=0
        team_runs[team]+=player['runs']
    print("Team Comparison:")
    sorted_teams=sorted(team_runs.items(),key=lambda x:x[1],reverse=True)
    for team, runs in sorted_teams:
        print(f"{team}: {runs} runs")

def show_team_dashboard(players):
    show_team_total_runs(players)
    show_top_team(players)
    show_team_comparison(players)
    
