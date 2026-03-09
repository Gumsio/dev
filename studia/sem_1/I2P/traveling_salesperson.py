n = int(input())
cities = {}
for _ in range(n):
    name, x, y = input().split()
    x, y = int(x), int(y)
    cities[name] = (x, y)
city_order = [_ for _ in input().split()]

start_city = city_order.pop(0)
x_0, y_0 = cities[start_city]
city_order.append(start_city)

total_dist = 0
for city in city_order:
    x, y = cities[city]
    dist = ((x_0 - x)**2+(y_0 - y)**2)**0.5
    total_dist += dist
    x_0, y_0 = x, y

print(total_dist)