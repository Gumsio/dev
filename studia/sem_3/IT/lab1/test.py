string = "abcd"
string_star = list(string)
string_star[-1] = "*"
string_star = ''.join(string_star)
print(string)
print(string_star)
