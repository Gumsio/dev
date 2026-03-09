user_0 = {
    'username': 'efermi',
    'first': 'enrico',
    'last': 'fermi',
}

for key, value in user_0.items():
    print(f"key: {key}, value: {value}")

favourite_languages = {
    'Kacper': 'French',
    'Tomek': 'Spanish',
    'Bartek': 'English',
    'Marek': 'Spanish',
}

not_liked_people = ['Bartek', 'Michał', 'Mietek']

for name, language in favourite_languages.items():
    if name in not_liked_people:
        print(f'Go away {name}! I dont like you!')
    else:
        print(f'Hello {name}! I see you like {language}')
    if 'Maciek' not in favourite_languages:
        print(f'Where is Maciek?')


for name in sorted(favourite_languages.keys()):
    print(name)

for language in favourite_languages.values():   #<--- with repetition
    print(language)

for language in set(favourite_languages.values()):   #<--- without repetition
    print(language)

