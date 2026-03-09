players = ['John', 'Paul', 'James', 'David', 'Bob', 'Dick']
print(players[0:3])
print(players[1:4])
print(players[:3])   #<--- stars at the beginning
print(players[2:])   #<--- stops at the end
print(players[-2:])  #<--- last two items
print(players[::2])  #<--- it goes from first to last item in the list but skips every other one 

new_players = players[:]  #<--- this creates a copy of an existing list
new_players.append('Mariusz')

print(players)
print(new_players)  #<--- previous operation changed only a copy list but didn't changed the original one