names = ['Kuba', 'Marcin', 'Krzystof', 'Kacper']
for name in names:
    print(f"Hello {name}")

squares_1 = []
for number in range(1, 6):  #<--- range() function stops at second value so it contains second_value - 1 items
    squares_1.append(number**2)
print(squares_1)

squares_2 = list(range(1,6))   #<--- list() function converts set into list
for i in range(5):
    squares_2[i] = squares_2[i]**2
print(squares_2)

even_numbers = list(range(2,11,2))   #<--- third input of range() function changes the step size
print(even_numbers)

harmonic_series = []
for i in range(1,11):
    harmonic_series.append(1/i)
print(harmonic_series)

print(f"Minimal value of first ten numbers of the harmonic sereis is {min(harmonic_series)}")
print(f"Maximal value of first ten numbers of the harmonic sereis is {max(harmonic_series)}")
print(f"Sum of first ten numbers of the harmonic series is approximately {round(sum(harmonic_series), 3)}")

squares_3 = [number**2 for number in range(1,6)]   #<--- list comprehensions allows to shorten the code
print(squares_3)
