n = int(input())
matrix = [[int(x) for x in input().split()] for row_count in range(n)]
delta = n-1
counter = -1
x, y = (0,0)
directions = [(1,0), (0,1), (-1,0), (0,-1)]
k = 0
spiral = [matrix[0][0]]

while delta > 0:
    dx, dy = directions[k]
    # print(f'dx = {dx} dy = {dy}')
    for i in range(delta):
        x += dx
        y += dy
        # print(f'x = {x} y = {y}')
        element = matrix[y][x]
        # print(f'element = {element}')
        spiral.append(element)
        # input()
    k = (k + 1) % len(directions)
    counter += 1
    if counter > 1:
        counter = 0
        delta -= 1

print(' '.join([str(el) for el in spiral]))