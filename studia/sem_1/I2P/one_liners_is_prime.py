s = input()
print('True') if 0 not in [int(s)%x for x in range(2, int(s))] else print('False')