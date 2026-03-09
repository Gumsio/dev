class Dog:
    '''Simple model of a dog'''

    def __init__(self, name, age):
        '''Initialize name and age attributes'''
        self.name = name
        self.age = age

    def sit(self):
        '''Simulate dog sitting in response to a command'''
        print(f'{self.name} is now sitting')
    
    def roll_over(slef):
        '''Simulate dog rolling over in response to a command'''
        print(f'{self.name} rolled over')

mati_dog = Dog('Mateusz', 12)
mati_dog.sit()