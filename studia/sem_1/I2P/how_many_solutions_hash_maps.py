import time
n, x, y = [int(x) for x in input().split()]

start = time.time()
x_func_values = {}
y_func_values = {}
vals = []
for q in range(n):
    for p in range(q+1, n+1):
        val = q**2 - p**2
        vals.append(val)
        xval = x*val
        yval = y*val
        x_func_values[xval] = 0
        y_func_values[xval] = 0
        y_func_values[yval] = 0
for val in vals:
    xval = x*val
    yval = y*val
    x_func_values[xval] += 1
    y_func_values[yval] += 1 

counter = 0
for x, x_occ in x_func_values.items():
    occ_num = y_func_values[x]
    counter += 2 * occ_num * x_occ
                
stop = time.time()
print(counter + (n+1)**2)
print(f'time = {stop-start}')


