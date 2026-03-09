import time
def get_sqr_diff(q, p):
    return q**2 - p**2

n, x, y = [int(x) for x in input().split()]
start = time.time()

func_values = []
for q in range(n):
    vector = [0]*(q+1)
    for p in range(q+1, n+1):
        vector.append(get_sqr_diff(q,p))
    func_values.append(vector)

counter = 0
for a in range(n):
    for c in range(a+1, n+1):
        xval = x*func_values[a][c]
        for d in range(n+1):
            for b in range(d+1, n+1):
                yval = y*func_values[d][b]
                if xval == yval: 
                    counter += 2
                if xval == -yval: 
                    counter += 2
                
stop = time.time()
print(counter + (n+1)**2)
print(f'time = {stop-start}')


