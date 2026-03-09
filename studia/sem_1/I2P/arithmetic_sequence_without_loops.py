n, k = input().split()
n, k = int(n), int(k)

l = []
def going_down(a, r):
    if a <= 0:
        l.append(str(a))
        return a
    else:
        x = going_down(a-r, r) + r
        l.append(str(x))
        return x
    
going_down(n,k)
l_complement = l[1:]
l_symmetric = list(reversed(l)) + l_complement
print(' '.join(l_symmetric))
