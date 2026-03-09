import itertools as iter
import time as t
import random as r
n, c = [int(_) for _ in input().split()]
stalls = [int(input()) for _ in range(n)]
'''n = r.randint(2,20)
c = r.randint(2,n)
stalls = [r.randint(0,10000) for _ in range(n)]
while len(set(stalls)) != len(stalls):
    stalls = list(set(stalls))
    while len(stalls) != n:
        stalls.append(r.randint(0,10000))'''

stalls.sort()

start1 = t.time()
max_dist = 0
for indices in iter.combinations(stalls, c):
    min_dist = indices[1] - indices[0]
    for i in range(c-1):
        dist = indices[i+1] - indices[i]
        min_dist = min(dist, min_dist)
    max_dist = max(max_dist, min_dist)
print(max_dist)
end1 = t.time()
#TOO SLOW

'''n, c = [int(_) for _ in input().split()]
stalls = [int(input()) for _ in range(n)]
stalls.sort()'''

start2 = t.time()
cows_pos = [stalls[0], stalls[-1]]
distances = [(cows_pos[1] - cows_pos[0], cows_pos[0], cows_pos[1])]
del stalls[0], stalls[-1]

for i in range(c-2):
    distances.sort()
    dist, a, b = distances.pop(-1)
    mid = (a+b)/2
    closest = stalls[0]
    d_min = abs(closest - mid)
    next_stall = [(closest, d_min)]
    for stall in stalls[1:]:
        d = abs(stall - mid)
        if d < d_min:
            d_min = d
            next_stall = [stall]
        elif d == d_min:
            print(stall)
            next_stall.append(stall)
    if len(next_stall) == 1:
        closest = next_stall[0]
    else:
        print(next_stall)
        l_counter = 0
        r_counter = 0
        for stall in stalls:
            if stall > a and stall < mid: l_counter += 1
            elif stall > mid and stall < b: r_counter += 1
        if l_counter >= r_counter: closest = max(next_stall)
        else: closest = min(next_stall)
    cows_pos.append(closest)
    stalls.remove(closest)
    distances.append((closest - a, a, closest))
    distances.append((b - closest, closest, b))
distances.sort()
print(distances[0][0])
end2 = t.time()

print(f'time1 = {end1-start1}\ntime2 = {end2-start2}')
