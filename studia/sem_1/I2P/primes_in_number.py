n = [char for char in input()]
primes = []
for i in range(len(n)):
    for j in range(i,len(n)):
        if n[i] == '0': continue
        sub_list = n[i:j+1]
        sub_str = ''.join(sub_list)
        sub_num = int(sub_str)
        divider_counter = 0
        for k in range(1, sub_num+1):
            if sub_num % k == 0: divider_counter += 1
        if divider_counter == 2 and sub_str not in primes: primes.append(sub_str)

primes.sort(reverse = True)
for prime in primes:
    print(prime)

