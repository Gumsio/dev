n, m = [int(x) for x in input().split()]
num_list = []
for input_num in range(n):
    numbers = [int(x) for x in input().split()]
    for element in numbers:
        num_list.append(element)
num_list.sort()

matrix = [num_list[x:x+n] for x in range(0, len(num_list), n)]

for el_id in range(n):
    msg = ''
    for vec_id in range(m):
        msg += str(matrix[vec_id][el_id]) + ' '
    print(msg)