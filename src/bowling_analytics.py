def show_total_wickets(players):
    total_wickets=0
    for player in players:
        total_wickets+=player.get('wickets',0)
    print(f"Total_wickets: {total_wickets}")

def show_best_bowler(players):
    bowlers=[player for player in players if 'wickets' in player]

    if not bowlers:
        print("No bowling data avaiable")
        return
    best_bowler=max(bowlers,key=lambda player:player['wickets'])
    print(f"Best Bowler: {best_bowler['name']}")
    print(f"Total Wickets: {best_bowler['wickets']}")    

def show_bowling_economy(players):
    for player in players:
        if player['role']=='bowler' and player['overs']>0:
            economy_rate=player['runs_conceded']/player['overs']
            print(f"Player :{player['name']},Economy:{economy_rate:.2f}")

def show_bowling_dashboard(players):
    show_total_wickets(players)
    show_best_bowler(players)
    show_bowling_economy(players)            
