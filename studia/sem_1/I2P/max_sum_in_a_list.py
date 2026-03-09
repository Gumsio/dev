l = [int(x) for x in input().split()]

max_sum = l[0]
curr = 0
for x in l:
    curr += x
    if curr < 0: curr = 0
    if curr > max_sum: max_sum = curr
    
print(max_sum)