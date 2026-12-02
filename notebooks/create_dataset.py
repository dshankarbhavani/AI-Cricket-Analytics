from src.player_analytics import show_player_dashboard
from src.team_analytics import show_team_dashboard
from src.match_analytics import show_match_dashboard
from src.bowling_analytics import show_bowling_dashboard

from data.match_data import matches

players=[
    
        {"name":"virat kohili","team":"RCB","role":"batsman","runs":120,"balls":80,"dismissals":4},
        {"name":"rohit sharma","team":"MI","role":"batsman","runs":100,"balls":70,"dismissals":5},
        {"name":"suresh raina","team":"CSK","role":"all-rounder","runs":80,"balls":50,"dismissals":2},
        {"name":"jasprit bumrah","team":"MI","role":"bowler","runs":20,"balls":10,"dismissals":0,"wickets":3,"overs":4,"runs_conceded":30},
        {"name":"kalsen","team":"SRH","role":"batsman","runs":60,"balls":18,"dismissals":1},
        {"name":"hardik","team":"PBSK","role":"all-rounder","runs":60,"balls":30,"dismissals":2,"wickets":2,"overs":3,"runs_conceded":20},
        {"name":"shami","team":"RR","role":"bowler","runs":10,"balls":5,"dismissals":1,"wickets":1,"overs":2,"runs_conceded":15}
]

show_player_dashboard(players)
show_team_dashboard(players)
show_match_dashboard(matches)
show_bowling_dashboard(players)