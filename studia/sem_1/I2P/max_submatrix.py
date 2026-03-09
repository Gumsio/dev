N, n = [int(x) for x in input().split()]
matrix = [[int(x) for x in input().split()] for row_counter in range(N)]
biggest_product = 0
for a_0 in range(N - (n-1)):
    for b_0 in range(N - (n-1)):
        a = a_0 + n
        b = b_0 + n
        submatrix = []
        for row in matrix[a_0:a]:
            submatrix.append(row[b_0:b])
        submatrix_transposed = []
        for j in range(n):
            column = []
            for i in range(n):
                column.append(submatrix[i][j])
            submatrix_transposed.append(column)
        product = 0
        for row in submatrix:
            for column in submatrix_transposed:
                for k in range(n):
                    product += row[k] * column[k]
        if product > biggest_product: biggest_product = product
print(biggest_product)