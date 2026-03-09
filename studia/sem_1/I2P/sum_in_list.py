l = [int(x) for x in input().split()]
k = int(input())
for loop_counter in range(k):
    i, j = [int(x) for x in input().split()]
    sub_sum = 0
    for i in range(i, j+1):
        sub_sum += l[i]
    print(sub_sum)