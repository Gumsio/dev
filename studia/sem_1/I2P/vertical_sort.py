def matrix_transpose(matrix):
    transposed_matrix = []
    for i in range(len(matrix[0])):
        column = [row[i] for row in matrix]
        transposed_matrix.append(column)
    return transposed_matrix

m, n = [int(x) for x in input().split()]
matrix = [[int(x) for x in input().split()] for loop_count in range(n)]
matrix = matrix_transpose(matrix)

for i, row in enumerate(matrix):
    row.sort()
    matrix[i] = row

matrix = matrix_transpose(matrix)

for i in range(n):
    string = ' '.join([str(x) for x in matrix[i]])
    print(string)