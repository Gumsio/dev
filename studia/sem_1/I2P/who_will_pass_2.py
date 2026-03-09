n = int(input())
matrix = [[int(x) for x in input().split()] for row_count in range(n)]
passed_matrix = []
for i, row in enumerate(matrix):
    passed_row = []
    for j, element in enumerate(row):
        if element >= 7:
            passed_row.append('1')
        else:
            score_sum = 0
            betters_counter = 0
            for k in range(n):
                if matrix[k][j] >= element: 
                    score_sum += matrix[k][j]
                    betters_counter += 1
            for tested_element in row:
                if tested_element >= element:
                    score_sum += tested_element
                    betters_counter += 1
            score_average = (score_sum - element)/(betters_counter - 1)
            passed_row.append('1') if score_average >= 7 else passed_row.append('0')
    passed_matrix.append(passed_row)
for row in passed_matrix:
    print(' '.join(row))