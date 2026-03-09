n, m = input().split()
n, m = int(n), int(m)
string = [x for x in input()]
longest_string = ''.join(string)
for loop_count in range(m):
    a, b, substr = input().split(';')
    a, b = int(a), int(b)
    substr_1 = ''.join(string[:min(a, b)])
    substr_2 = ''.join(string[max(a, b) + 1:])
    string = str(substr_1) + substr + str(substr_2)
    if len(string) > len(longest_string):
        longest_string = string
print(string)
print(longest_string)

