import random as r
import time as t

#n = int(input())
l = [r.randint(1, int(1e5)) for x in range(int(1e4))]

start1 = t.time()
for num in l:
    is_prime = True
    if num % 2 == 0 or num == 1: is_prime = False
    for i in range(3, num, 2):
        if num % i == 0:
            is_prime = False
            break
    print('YES') if is_prime else print('NO')
end1 = t.time()

start2 = t.time()
primes = [2]
for num in range(3,max(l) + 1):
    is_prime = True
    for prime in primes:
        if num % prime == 0:
            is_prime = False
            break
    if is_prime: primes.append(num)
for num in l:
    print('YES') if num in primes else print('NO')
end2 = t.time()
print(len(primes))

print(f'first algorithm: {end1 - start1}s')
print(f'second algorithm: {end2 - start2}s')
