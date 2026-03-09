n = int(input())
l = [int(x) for x in input().split()]
l.sort()
cond = False
for i in range(n - 1):
    if abs(l[i] - l[i+1]) == 1:
        cond = True
        break
print('YES') if cond else print('NO')