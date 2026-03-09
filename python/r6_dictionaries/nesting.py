alien_0 = {'color': 'black', 'points': 5}
alien_1 = {'color': 'white', 'points': 25}
alien_2 = {'color': 'green', 'points': 12}

aliens = [alien_0, alien_1, alien_2]   #This is called nesting i.e. list containing dictionaries containing things

for alien in aliens:
    print(alien)

aliens = []

for number_of_aliens in range(30):   #This tells program to make 30 aliens
    new_alien = {'color': 'green', 'points': 5}
    aliens.append(new_alien)

for alien in aliens[:5]:
    print(alien)            #This prints out first 5 aliens out of all 30

print(f'Total amount of green aliens is {len(aliens)}')

for alien in aliens[:3]:            #This changes parameters of first 3 aliens
    if alien['color'] == 'green':
        alien['color'] = 'yellow'
        alien['points'] = 10

for alien in aliens[:5]:
    print(alien)


pizza = {'crust': 'thin', 'extra_sauce': True, 'toppings': ['cheese', 'mushrooms', 'peperoni']}     #nesting also means storing a list inside of a dictionary

print(f'You ordered a pizza with {pizza['crust']} crust and following toppings:')
for topping in pizza['toppings']:
    print(topping)
if pizza['extra_sauce']:
    print('Your pizza has extra sauce on it :)')


favourite_languages = {
    'tomek': ['english', 'french'],
    'marcin': ['spanish', 'cech'],
    'halina': ['french'],
    'monika': ['polish', 'latvian'],
}
for name, languages in favourite_languages.items():
    print(f'{name.title()} favourite languages are:')
    for language in languages:
        print(f'\t{language.title()}')