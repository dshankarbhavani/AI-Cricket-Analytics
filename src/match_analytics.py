def show_total_matches(matches):
    total_matches=len(matches)
    print(f"Total Matches: {total_matches}")

def show_total_wins(matches):
    team_wins={}
    for match in matches:
        winner=match['winner']
        if winner not in team_wins:
            team_wins[winner]=0
            
        team_wins[winner]+=1

    for team,wins in team_wins.items():
        print(f"{team}:{wins} wins")

def show_most_successful_team(matches):
    team_wins={}
    for match in matches:
        winner=match['winner']
        if winner not in team_wins:
            team_wins[winner]=0
        team_wins[winner]+=1    
    top_team=max(team_wins,key=team_wins.get) 

    print(f"Most successful team: {top_team}")
    print(f"Toatl wins:{team_wins[top_team]}")

def show_match_winner_details(matches):
    for match in matches:
        print(f"Match ID:{match['match_id']}")
        print(f"Team:{match['team1']}vs {match['team2']}")
        print(f"Winner:{match['winner']}")
        print(f"Score:{match['team1_score']}-{match['team2_score']}")
        print(f"Winner:{match['winner']}")

def show_match_dashboard(matches):
     show_total_matches(matches)
     show_total_wins(matches)
     show_most_successful_team(matches)
     show_match_winner_details(matches)
            





