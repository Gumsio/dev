def reverse_row(matrix, row_index):
    #reverse given row in given matrix
    row = matrix[row_index]
    row_reversed = [x for x in reversed(row)]
    matrix[row_index] = row_reversed
    return matrix


def reverse_column(matrix, column_index):
    #reverse given column in given matrix
    column = []
    for row in matrix:
        column.append(row[column_index])
    column_reversed = [x for x in reversed(column)]
    for i in range(len(column)):
        matrix[i][column_index] = column_reversed[i]
    return matrix


def transpose(matrix):
    #transpose given matrix
    matrix_transposed = []
    for i in range(len(matrix[0])):
        vector = []
        for row in matrix:
            vector.append(row[i])
        matrix_transposed.append(vector)
    return matrix_transposed


n, m = input().split()
n, m = int(n), int(m)
matrix = []
for loop_count in range(n):
    vector = [x for x in input().split()]
    matrix.append(vector)

k = int(input())
for operation_count in range(k):
    message = input().split()
    operation = message[0]
    if len(message) > 1:
        index = message[1]
        index = int(index)
    match operation:
        case 'RR':
            matrix = reverse_row(matrix, index)
        case 'RC':
            matrix = reverse_column(matrix, index)
        case 'T':
            matrix = transpose(matrix)

for row in matrix:
    print(' '.join(row))
