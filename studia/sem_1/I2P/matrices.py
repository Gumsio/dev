n = int(input())
matrix = [[x for x in input().split()] for row_num in range(n)]
matrix_0 = [[x for x in input().split()] for row_num in range(n-1)]

is_possible = False

for i, row in enumerate(matrix):
    for j, element in enumerate(row):
        matrix_copy = matrix[:]
        matrix_copy.remove(matrix[i])
        for k, vector in enumerate(matrix_copy):
            vector.remove(vector[j])
            matrix_copy[k] = vector
        print(matrix)
        print(matrix_copy,'\n')

