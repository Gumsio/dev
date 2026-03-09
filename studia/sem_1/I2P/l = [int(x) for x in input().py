l = [int(x) for x in input().split()]
k = int(input())
for loop_counter in range(k):
    i, j = [int(x) for x in input().split()]
    print(sum(l[i:j+1]))