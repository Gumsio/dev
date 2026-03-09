n = int(input())
players = {}
for loop_count in range(n):
    message = input().split()
    name_1 = message[0].split(':')[0]
    points_1 = int(message[0].split(':')[1])
    name_2 = message[1].split(':')[0]
    points_2 = int(message[1].split(':')[1])
    if name_1 not in players:
        players[name_1] = {'total_score': 0, 'matches_won': 0}
    if name_2 not in players:
        players[name_2] = {'total_score': 0, 'matches_won': 0}
    players[name_1]['total_score'] += points_1
    players[name_2]['total_score'] += points_2
    if points_1 > points_2:
        players[name_1]['matches_won'] += 1
    elif points_2 > points_1:
        players[name_2]['matches_won'] += 1

players_sorted = sorted(players.items(), key = lambda x: x[1]['matches_won'], reverse = True)

for i in range(len(players)):
    for j in range(i + 1, len(players)):
        if players_sorted[i][1]['matches_won'] == players_sorted[j][1]['matches_won']:
            if players_sorted[i][1]['total_score'] == players_sorted[j][1]['total_score']:
                if players_sorted[i][0] > players_sorted[j][0]:
                    players_sorted[i], players_sorted[j] = players_sorted[j], players_sorted[i]
            elif players_sorted[i][1]['total_score'] < players_sorted[j][1]['total_score']:
                players_sorted[i], players_sorted[j] = players_sorted[j], players_sorted[i] 

for player in players_sorted:
    print(player[0])