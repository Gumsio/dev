cars = ["bmw", "toyota", "audi", "volvo"]
cars.sort()
print(cars)

cars.sort(reverse=True)            # .sort() method changes list's order to alphabetical permanently
print(cars)

print(sorted(cars))                # sorted() function changes list's order to alphabetical nonpermanently
print(cars)

num = [1, 12, 32, 5, 57]
print(num)
num.reverse()
print(num)

print(len(cars))
print(len(num))

