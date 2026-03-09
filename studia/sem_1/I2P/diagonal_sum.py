n, m = input().split()
n, m = int(n), int(m)
matrix = []
for loop_count in range(n):
    vector = [int(x) for x in input().split()]
    matrix.append(vector)

biggest_sum = 0
for i_0 in range(n):
    if i_0 == 0:
        for j_0 in range(m):
            sum_ = 0
            i = i_0
            j = j_0
            while i <= n-1 and j <= m-1:
                sum_ += matrix[i][j]
                i += 1
                j += 1
            if sum_ > biggest_sum:
                biggest_sum = sum_
    j_0 = 0
    sum_ = 0
    i = i_0
    j = j_0
    while i <= n-1 and j <= m-1:
        sum_ += matrix[i][j]
        i += 1
        j += 1
    if sum_ > biggest_sum:
        biggest_sum = sum_

#the same procedure but other direction of diagonals

for i_0 in range(n):
    if i_0 == 0:
        for j_0 in range(m):
            sum_ = 0
            i = i_0
            j = j_0
            while i <= n-1 and abs(j) <= m-1 and j >= 0:
                sum_ += matrix[i][j]
                i += 1
                j -= 1
            if sum_ > biggest_sum:
                biggest_sum = sum_
    j_0 = m-1
    sum_ = 0
    i = i_0
    j = j_0
    while i <= n-1 and abs(j) <= m-1 and j >= 0:
        sum_ += matrix[i][j]
        i += 1
        j -= 1
    if sum_ > biggest_sum:
        biggest_sum = sum_

print(biggest_sum)
                