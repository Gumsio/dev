n, m = input().split()
n = int(n)
m = int(m)
s = [x for x in input()]
matrix = []
for loop_count in range(n):
    vector = [x for x in input()]
    matrix.append(vector)

in_matrix = False

for i in range(n):
    for j in range(m):
        if in_matrix:
            break

        if j+len(s) <= m:
            vector = matrix[i][j:j+len(s)]
            r_vector = []
            for char in reversed(vector):
                 r_vector.append(char)
            if s == vector or s == r_vector:
                in_matrix = True


        if i+len(s) <= n:
            column = [list_[j] for list_ in matrix[i:i+len(s)]]
            r_column = []
            for char in reversed(column):
                r_column.append(char)
            if s == column or s == r_column:
                in_matrix = True

if in_matrix:
    print('YES')
else:
    print('NO')

