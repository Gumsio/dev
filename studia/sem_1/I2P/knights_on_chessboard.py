n = int(input())
coordinates = []
for i in range(n):
    row = [char for char in input()]
    for j, piece in enumerate(row):
        if piece == 's':
            coordinates.append((i,j))
moves = 0
for x_0, y_0 in coordinates:
    for x, y in coordinates:
        if abs(x_0 - x) * abs(y_0 - y) == 2:
            moves += 1
print(moves)