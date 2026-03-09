n = int(input())
matrix = []
for iteration in range(n):
    row = [int(x) for x in input().split()]
    matrix.append(row)

def summation(array, start_row, start_column, end_row, end_column):
    sum = 0
    for i in range(start_row, end_row + 1):
        for j in range(start_column, end_column + 1):
            sum += array[i][j]
    return sum

max_sum = matrix[0][0]
for a in range(n):
    for b in range(n):
        #(a,b) are coordinates of the starting point - pivot
        for c in range(a, n):
            for d in range(b, n):
                #(c,d) are coordinates of the ending point that is on the opposite side from pivot
                result = summation(matrix, a, b, c, d)
                if result > max_sum:
                    max_sum = result

print(max_sum)