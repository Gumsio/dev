cars = ['audi', 'toyota', 'bmw', 'subaru', 'honda']

for car in cars:
    if car == 'bmw':
        print(car.upper())
    else:
        print(car.title())

num1 = 12
num2 = 6

print(num1 >= 5 and num2 >= 5)
print(num1 <= 10 or num2 <= 10)
print('volvo' in cars)

numbers = list(range(6))
print(numbers)
print(6 in numbers)
print(6 not in numbers)

age = 20

if age < 8:
    price = 10
elif age < 18:
    price = 20
else:
    price = 40

print(f"The price for a ticket is {price}")
