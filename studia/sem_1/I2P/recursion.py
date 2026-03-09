numbers = input().split()

def summation(array, i):
    if i > 0:    
        result = int(array[i]) + summation(array, i - 1)
    else:
        result = int(array[i])
    return result

sum = summation(numbers, len(numbers) - 1)
print(sum)