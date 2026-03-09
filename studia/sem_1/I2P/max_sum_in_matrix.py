n = int(input())
matrix = [[int(x) for x in input().split()] for _ in range(n)]

max_sum = 0
for col_start in range(n):
    for col_end in range(col_start, n):
        curr = 0
        for r_id in range(n):
            curr += sum(matrix[r_id][col_start : col_end + 1])
            if curr < 0: curr = 0
            if max_sum < curr: max_sum = curr
print(max_sum)
