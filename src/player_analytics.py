from functools import reduce

def show_top_player(players):
    top_player=max(players,key=lambda player:player['runs'])
    print(f"Top Player: {top_player['name']} with {top_player['runs']} runs")

def show_second_top_player(players):
    sorted_players=sorted(players,key=lambda player:player['runs'],reverse=True)
    if len(sorted_players) >= 2:
        print(f"Second Top Player: {sorted_players[1]['name']} with {sorted_players[1]['runs']} runs")
    else:
        print("Not enough players to determine the second top player.")
def show_player_strike_rate(players):
    for player in players:
        if player['balls']>0:
            strike_rate=(player['runs']/player['balls'])*100
            print(f"{player['name']},strike rate: {strike_rate:.2f}%") 

def show_batting_average(players):
    for player in players:
        if player['dismissals']>0:
            batting_average=player['runs']/player['dismissals']
            print(f"{player['name']},batting average: {batting_average:.2f}")  

def show_mi_total_runs(players):
    mi_player=filter(lambda player:player['team']=='MI', players)
    mi_runs=map(lambda player:player['runs'], mi_player)
    total_runs=reduce(lambda a,b: a+b , mi_runs,0)
    print(f"Mi Total runs:{total_runs}")                      

def show_player_dashboard(players):
    show_top_player(players)
    show_second_top_player(players)
    show_player_strike_rate(players)
    show_batting_average(players)
    show_mi_total_runs(players)