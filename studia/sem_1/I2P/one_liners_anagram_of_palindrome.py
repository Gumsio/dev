# number of char - len([x for x in s])
# number of char mod 2 - len([x for x in s]) % 2
# set of characters in s - set([x for x in s])
# numbers of occurrences of chars in s - [[x for x in s].count(chr) for chr in set([x for x in s])], e.g. s = aabbc - [2,2,1]
# numbers of occurrences of chars in s mod 2 - [[x for x in s].count(chr) % 2 for chr in set([x for x in s])], e.g. s = aabbc - [0,0,1]
s = input()
print('True') if ( len([x for x in s]) % 2 ) - ( [[x for x in s].count(chr) % 2 for chr in set([x for x in s])].count(1) ) == 0 else print('False')