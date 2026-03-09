n = int(input())
array = [int(x) for x in input().split()]
sums = []

for ai in range(n):
    for aj in range(n):
        sum_a = sum(array[ai : aj+1 : 2])
        for bi in range(n):
            for bj in range(n):
                sum_b = sum(array[bi : bj+1 : 3])
                if sum_a == sum_b:
                    sums.append(sum_a)

sums.sort()
print(sums[-1])