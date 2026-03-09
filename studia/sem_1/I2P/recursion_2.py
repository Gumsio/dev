n = int(input())
a = [1, 1]
for i in range(n):
    a.append(1 + a[i + 1 - a[a[i]]])
print(a[n])