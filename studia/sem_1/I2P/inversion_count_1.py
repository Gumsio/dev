n = int(input())
A = [int(input()) for _ in range(n)]

inv_counter = 0
for i in range(n):
    for j in range(i+1, n):
        if A[i] > A[j]: inv_counter += 1
print(inv_counter)