def greet_user(username):
    print(f"Hello {username.title()}!")

greet_user('maciek')
print('\n')


def pet(pet_type, pet_name = 'maciek'):
    print(f'I have a pet {pet_type}!')
    print(f"Its name is {pet_name.title()}!")

pet(pet_name = 'john', pet_type = 'hamster')   #<--- order can be changed
pet('dog')   #<--- second parameter is set as default value
