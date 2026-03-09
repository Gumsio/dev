'''n, c = [int(_) for _ in input().split()]
stalls = [int(input()) for _ in range(n)]
stalls = list(zip(range(n), sorted(stalls)))  #id of the stall, coordinate of the stall'''

import random as r
import itertools as iter
import time

n = r.randint(2, 20)
time.sleep(1)
c = r.randint(2, n)
print(n,c )
stalls = [r.randint(1, 10000) for _ in range(n)]
while len(set(stalls)) != len(stalls):
    stalls = list(set(stalls))
    stalls.append(r.randint(1, 10000))
stalls_og = stalls[:]
stalls = list(zip(range(n), sorted(stalls)))

####
max_dist = 0
for indices in iter.combinations(stalls_og, c):
    min_dist = indices[1] - indices[0]
    for i in range(c-1):
        dist = indices[i+1] - indices[i]
        min_dist = min(dist, min_dist)
    max_dist = max(max_dist, min_dist)
print(f'distance_1 = {max_dist}')
####

a_id, a = stalls[0]
b_id, b = stalls[-1]
distances = [{'dist': b-a,
              'str_point': (a_id, a),
              'end_point': (b_id, b),}]
stalls_chosen = [a,b]
for i in range(c-2):
    distances.sort(key = lambda x: x['dist'])
    for i in range(1, n):
        distance = distances[-i]
        a_id, a = distance['str_point']
        b_id, b = distance['end_point']
        if b_id - a_id != 1: 
            del distances[-i]
            break
    mid = (b + a) / 2
    min_d = b - a
    next_stall = [(a_id, a)]
    for stall_id, stall in stalls[a_id+1 : b_id]:  #choosing the closest stall to the mid-point
        d = abs(mid - stall)
        if d == min_d: 
            next_stall.append((stall_id, stall))
        elif d < min_d:
            min_d = d
            next_stall = [(stall_id, stall)]

    if len(next_stall) != 1:  #case when two stalls are in the same distance from the mid-point
        next_stall.sort()
        stall_l_id = next_stall[0][0]
        stall_r_id = next_stall[1][0]
        if stall_l_id - a_id - 1 < b_id - stall_r_id - 1: del next_stall[1]
        else: del next_stall[0]

    new_stall_id, new_stall = next_stall[0]  #adding new stall to already chosen ones
    distance1 = {'dist': new_stall - a,
                'str_point': (a_id, a),
                'end_point': (new_stall_id, new_stall),}
    distance2 = {'dist': b - new_stall,
                'str_point': (new_stall_id, new_stall),
                'end_point': (b_id, b),}
    distances.extend([distance1, distance2])
    stalls_chosen.append(new_stall)

distances.sort(key = lambda x: x['dist'])

print(f'distance_2 = {distances[0]['dist']}')

print(f'coordinates of stalls: {stalls_og}')
