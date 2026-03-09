'''n = int(input())
weights = [int(x) for x in input().split()]
min_diff = 1000
for t in range(n):
    s_1 = sum(weights[:t+1])
    s_2 = sum(weights[t+1:])
    diff = abs(s_1 - s_2)
    if diff < min_diff:
        min_diff = diff
print(min_diff)
too slow'''

n = int(input())
weights = [int(x) for x in input().split()]
s_1 = weights[0]
s_2 = sum(weights[1:])
min_diff = abs(s_2 - s_1)
for t in range(1, n):
    w = weights[t]
    s_1 += w
    s_2 -= w
    diff = abs(s_2 - s_1)
    if diff < min_diff:
        min_diff = diff
print(min_diff)
