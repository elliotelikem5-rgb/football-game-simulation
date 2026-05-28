from typing import List
from teams import Team

class Standings:
    def __init__(self, teams: List[Team]):
        self.teams = teams
    
    def get_sorted_standings(self) -> List[Team]:
        return sorted(self.teams, key=lambda t: (t.points, t.goal_difference, t.goals_for), reverse=True)
    
    def print_standings(self):
        sorted_teams = self.get_sorted_standings()
        print("\n" + "="*110)
        print(f"{'Pos':<5} {'Team':<25} {'MP':<5} {'W':<5} {'D':<5} {'L':<5} {'GF':<5} {'GA':<5} {'GD':<6} {'PTS':<5}")
        print("="*110)
        
        for i, team in enumerate(sorted_teams, 1):
            print(f"{i:<5} {team.name:<25} {team.matches_played:<5} {team.wins:<5} {team.draws:<5} {team.losses:<5} {team.goals_for:<5} {team.goals_against:<5} {team.goal_difference:<6} {team.points:<5}")
        
        print("="*110 + "\n")
    
    def get_top_scorers(self, limit: int = 10) -> List[tuple]:
        scorers = []
        for team in self.teams:
            for player in team.all_players:
                if player.goals > 0:
                    scorers.append((player.name, team.name, player.goals))
        scorers.sort(key=lambda x: x[2], reverse=True)
        return scorers[:limit]
    
    def print_statistics(self):
        print("\n" + "="*80)
        print("TOP SCORERS")
        print("="*80)
        print(f"{'Player':<30} {'Team':<25} {'Goals':<10}")
        print("-"*80)
        for player, team, goals in self.get_top_scorers():
            print(f"{player:<30} {team:<25} {goals:<10}")
