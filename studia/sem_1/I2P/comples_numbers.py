import cmath
a, b = [x for x in input().split(' + ')]
b = int(b.rstrip('j'))
a = int(a)

z = complex(a, b)
r, phi = cmath.polar(z)
print(r, '\n', phi)