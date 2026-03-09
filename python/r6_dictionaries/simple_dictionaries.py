alien_1 = {'colour': 'green', 'weapon': 'laser gun', 'hp': 15}
print(alien_1['hp'])
alien_1['hp'] = 12
print(alien_1['hp'])

alien_1['is_alive'] = True

for item in alien_1:
    print(f'{item}: {alien_1[item]}')

##################################################################################

alien_2 = {'x': 0, 'y': 0, 'v_x': 0.5, 'v_y': 0.2}
t = 10

print(f'\nCoordinates of alien at the start are: {alien_2['x']}, {alien_2['y']}')
alien_2['x'] = alien_2['v_x'] * t
alien_2['y'] = alien_2['v_y'] * t
print(f'Coordinates of alien after {t} seconds are: {alien_2['x']}, {alien_2['y']}\n')

##################################################################################

foods = {'pizza': 'good', 'onion': 'polish', 'bigos': True}
print(foods)
del foods['pizza']
print(f'{foods}\n')

##################################################################################

countries = ['GB', 'France', 'Italy', 'Poland']
capital_city = ['London', "Paris", 'Rome', "Warsaw"]
country_and_capital = {}

for i in range(len(countries)):
    country_and_capital[countries[i]] = capital_city[i]
print(f'{country_and_capital}\n')

##################################################################################

alien_1 = {'colour': 'green', 'weapon': 'laser gun'}
health = alien_1.get('hp', 'This alien is immortal')
print(health)