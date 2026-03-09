motorcycles = ["Honda", "Yamaha", "Suzuki"]
print(motorcycles)

motorcycles[2] = "Ducati"
print(motorcycles)

motorcycles.append("Harley")
print(motorcycles)

motorcycles.insert(1,"Suzuki")
print(motorcycles)

list = []
list.append("LOL")
print(list)

del motorcycles[2]
print(motorcycles)

popped_motorcycle = motorcycles.pop(2) #<--- nie wpisując żadnego indeksu, automatycznie wybierany jest ostatni element listy
print(motorcycles)
print(popped_motorcycle)

motorcycles.remove("Suzuki")
print(motorcycles)
