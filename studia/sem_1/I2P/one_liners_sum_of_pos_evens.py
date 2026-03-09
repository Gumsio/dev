s = input()
print(sum([int(x) for x in s.split() if int(x)%2 == 0 and int(x)>0]))