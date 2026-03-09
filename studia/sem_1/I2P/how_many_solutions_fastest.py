import time

n, x, y = [int(x) for x in input().split()]
start = time.time()

x_func_values = []
y_func_values = []
for q in range(n):
    for p in range(q+1, n+1):
        val = q**2 - p**2
        x_func_values.append(x*val)
        y_func_values.append(y*val)

counter = 0
for x in x_func_values:
    occ_num = y_func_values.count(x)
    counter += 2 * occ_num
                
stop = time.time()
print(counter + (n+1)**2)
print(f'time = {stop-start}')



