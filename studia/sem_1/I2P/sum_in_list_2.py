l = [int(_) for _ in input().split()]
n = len(l)
k = int(input())
indices = []
for idx in range(k):
    x, y = input().split()
    indices.append([(int(x), int(y)), idx])
indices.sort(key = lambda x: x[0])

sums = []
start = 0
prev_sum = None
for i in range(n):
    for pivot, (idxs, position) in enumerate(indices[start:]):
        if idxs[0] == i:
            j = idxs[1]
            if not prev_sum:
                prev_sum = sum(l[i : j+1])
                prev_j = j
            _sum = prev_sum + sum(l[prev_j+1 : j+1])
            sums.append((_sum, position))
            prev_sum = _sum
            prev_j = j
        elif idxs[0] > i: 
            start = pivot
            break
    if len(sums) == len(indices): break
    prev_sum = None
sums.sort(key = lambda x: x[1])

for s in sums: print(s[0])