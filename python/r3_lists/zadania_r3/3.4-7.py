guests = ['Michael Jordan', 'Pudzian', 'Mariusz Max Kolonko', 'Arnold Boczek', 'Adam Mickiewicz']

print(f'Im inviting You {guests[0]} to diner')
print(f'Im inviting You {guests[1]} to diner')
print(f'Im inviting You {guests[2]} to diner')
print(f'Im inviting You {guests[3]} to diner')
print(f'Im inviting You {guests[4]} to diner')

print(f'\n{guests[-1]} wont make it. Instead of him I will invite Maryla Rodowicz')
guests[-1] = 'Maryla Rodowicz'
print(guests)

print('I just found 3 extra chairs')
guests.insert(0, 'Robert Lewandowski')
guests.insert(3, 'Grappa Ice')
guests.append('Herobrine')
print(guests)

print('I broke almost all of my chairs. Now only 2 left')
pop_guest = guests.pop()
print(f'Im sorry to inform that You are not invited {pop_guest}')
pop_guest = guests.pop()
print(f'Im sorry to inform that You are not invited {pop_guest}')
pop_guest = guests.pop()
print(f'Im sorry to inform that You are not invited {pop_guest}')
pop_guest = guests.pop()
print(f'Im sorry to inform that You are not invited {pop_guest}')
pop_guest = guests.pop()
print(f'Im sorry to inform that You are not invited {pop_guest}')
pop_guest = guests.pop()

print(f'{guests[0]} you are still invited')
print(f'{guests[1]} you are still invited')

del guests[0], guests[0]
print(guests)