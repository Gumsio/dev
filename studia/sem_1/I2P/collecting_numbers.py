import itertools
import random
n = int(input())
matrix = [[int(x) for x in input().split()] for row_counter in range(n)]

dir = {'r': (0,1), 'd': (1,0)}
dir_taken = []
for i in range(n - 1):
    dir_taken.append('r')
    dir_taken.append('d')
paths = set(itertools.permutations(dir_taken))

max_sum = 0
for path in paths:
    sum = 0
    x, y = (0,0)
    sum += matrix[y][x]
    for direction in path:
        x += dir[direction][0]
        y += dir[direction][1]
        sum += matrix[y][x]
    if sum > max_sum: max_sum = sum

print(max_sum)