n, m = [int(x) for x in input().split()]
matrix = []
for loop_count in range(n):
    matrix.append([int(x) for x in input().split()])


test_matrix = matrix[:]
columns_with_0s = []
for i, row in enumerate(test_matrix):
    for j, element in enumerate(row):
        if element == 0:
            columns_with_0s.append(j)
            vector_of_0s = [0 for x in range(m)]
            matrix[i] = vector_of_0s

for j in columns_with_0s:
    for row in matrix:
        row[j] = 0


for row in matrix:
    string_vector = [str(x) for x in row]
    string = ' '.join(string_vector)
    print(string)