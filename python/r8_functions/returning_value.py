def get_formatted_name(first_name, last_name, middle_name = ''):
    """Returns a full name, neatly formated"""
    if middle_name:
        full_name = f'{first_name.title()} {middle_name.title()} {last_name.title()}'
    else:
        full_name = f'{first_name.title()} {last_name.title()}'
    return full_name

musician = get_formatted_name('jimi', 'hendrix')
fighter = get_formatted_name('kim', 'lee', 'bruce')
print(musician)
print(fighter)


def build_person(first_name, last_name, middle_name = '', age = None):
    person = {'first': first_name, 'last': last_name}
    if middle_name:
        person['middle'] = middle_name
    if age:
        person['age'] = age
    return person

writter = build_person('stephen', 'king', age = 77)
politician = build_person('mariusz', 'kolonko', 'max', 59)
print(writter, politician)