n = int(input())
coordinates = []
for i in range(n):
    vector = [int(x) for x in input().split()]
    for index, value in enumerate(vector):
        if value == 1: coordinates.append((i+1, index+1))

max_dist = 1000
for i in range(len(coordinates)):
    a_1, b_1 = coordinates[i]
    for j in range(i+1, len(coordinates)):
        a_2, b_2  = coordinates[j]
        dist = abs(a_1 - a_2) + abs(b_1 - b_2)
        if dist < max_dist and a_2 % a_1 == 0 and b_2 % b_1 == 0:
            max_dist = dist

print(max_dist)