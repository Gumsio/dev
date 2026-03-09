import numpy as np

arr = np.arange(10)
np.random.shuffle(arr)
arr = list(arr)

# insertion sort
def insertion_sort(a):
    for i in range(1, len(a)):
        j = i
        print(f"New iteration, Now we focus on a number: {a[j]}")
        while j > 0 and a[j] < a[j-1]:
            swap(a, j, j-1)
            j -= 1

# swap i-th and j-th value of the list a
def swap(a, i, j):
    print(f"swapping {a[i]} with {a[j]}")
    a[i], a[j] = a[j], a[i]
    print(f"list after the swap: {a}\n")

print(f"Starting with a list: {arr}")
insertion_sort(arr)
print(f'Ending with a list: {arr}')