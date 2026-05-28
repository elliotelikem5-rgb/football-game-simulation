import itertools
from teams import Team, TEAMS_CONFIG, create_team
from matches import Match
from standings import Standings

class FootballLeague:
    def __init__(self):
        self.teams = []
        self.matches = []
        self.standings = None
        self.match_id = 0
        
        for config in TEAMS_CONFIG:
            team = create_team(config)
            self.teams.append(team)
        
        self.standings = Standings(self.teams)
    
    def generate_fixtures(self) -> list:
        fixtures = []
        team_pairs = list(itertools.combinations(self.teams, 2))
        
        for home_team, away_team in team_pairs:
            self.match_id += 1
            fixtures.append((home_team, away_team, self.match_id))
            self.match_id += 1
            fixtures.append((away_team, home_team, self.match_id))
        
        return fixtures
    
    def simulate_season(self):
        print("\n" + "="*100)
        print("FOOTBALL LEAGUE SEASON SIMULATION")
        print("="*100)
        print(f"\nTotal Teams: {len(self.teams)}")
        print(f"Total Matches: {len(self.teams) * (len(self.teams) - 1)}")
        print(f"Matches per Team: {(len(self.teams) - 1) * 2}")
        print("\nStarting season simulation...\n")
        
        fixtures = self.generate_fixtures()
        matches_per_day = len(self.teams) // 2
        
        for matchday, i in enumerate(range(0, len(fixtures), matches_per_day), 1):
            matchday_fixtures = fixtures[i:i+matches_per_day]
            
            print(f"MATCHDAY {matchday}")
            print("-"*100)
            
            for home_team, away_team, match_id in matchday_fixtures:
                match = Match(home_team, away_team, match_id)
                result = match.simulate_match()
                self.matches.append(match)
                print(f"  {result}")
            
            if matchday % 5 == 0:
                print(f"\nStandings after Matchday {matchday}:")
                self.standings.print_standings()
        
        print("\n" + "="*100)
        print("SEASON COMPLETE")
        print("="*100)
    
    def print_final_standings(self):
        print("\n" + "="*100)
        print("FINAL LEAGUE STANDINGS")
        print("="*100 + "\n")
        self.standings.print_standings()
    
    def print_season_statistics(self):
        print("\n" + "="*100)
        print("SEASON STATISTICS")
        print("="*100 + "\n")
        self.standings.print_statistics()
    
    def get_top_team(self) -> Team:
        sorted_teams = self.standings.get_sorted_standings()
        return sorted_teams[0] if sorted_teams else None
    
    def get_bottom_teams(self, count: int = 3) -> list:
        sorted_teams = self.standings.get_sorted_standings()
        return sorted_teams[-count:] if len(sorted_teams) >= count else sorted_teams

def main():
    league = FootballLeague()
    league.simulate_season()
    league.print_final_standings()
    league.print_season_statistics()
    
    champion = league.get_top_team()
    relegated = league.get_bottom_teams(3)
    
    print("\n" + "="*100)
    print("SEASON SUMMARY")
    print("="*100)
    if champion:
        print(f"\nChampion: {champion.name}")
        print(f"Points: {champion.points} | W:{champion.wins} D:{champion.draws} L:{champion.losses}")
    
    print(f"\nRelegated Teams:")
    for team in relegated:
        print(f"- {team.name} ({team.points} pts)")
    
    print("\n" + "="*100 + "\n")

if __name__ == "__main__":
    main()
