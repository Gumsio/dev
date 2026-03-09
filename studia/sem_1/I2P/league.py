n, m, t = [int(x) for x in input().split()]
team_scores = {}

for team_counter in range(n):
    team_name = input()
    team_scores[team_name] = {'matches_played': 0, 'matches_won': 0}

for match_counter in range(m):
    team_1, team_2, goals_1, goals_2 = input().split(':')
    winner = team_1 if int(goals_1) > int(goals_2) else team_2
    team_scores[team_1]['matches_played'] += 1
    team_scores[team_2]['matches_played'] += 1
    team_scores[winner]['matches_won'] += 1

possible_teams = []
for name, value in team_scores.items():
    played = value['matches_played']
    won = value['matches_won']
    if won + (n-1) - played >= t:
        possible_teams.append(name)

possible_teams.sort()
for team in possible_teams:
    print(team)
