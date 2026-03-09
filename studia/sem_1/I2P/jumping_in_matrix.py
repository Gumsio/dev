n = int(input())  #square matrix dimensions
i, j = [int(x) for x in input().split()]  #(i, j) are the starting coordinates
matrix = []
for loop_count in range(n):
    matrix.append([int(x) for x in input().split()])

done_a_move = True
while done_a_move:
    done_a_move = False
    row = matrix[i]
    current_element = row[j]
    for index, element in enumerate(row):
        if element < current_element:
            current_element = element
            j = index
            done_a_move = True
    column = [vector[j] for vector in matrix]
    for index, element in enumerate(column):
        if element < current_element:
            current_element = element
            i = index
            done_a_move = True
    
print(f'{i} {j}')
