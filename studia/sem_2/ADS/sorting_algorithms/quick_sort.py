import numpy as np

arr = np.arange(10)
np.random.shuffle(arr)
arr = list(arr)

# quick sort
def quick_sort(a, start, end):
    if start < end:
        print(f'\nWe work with list {a[start : end + 1]}')
        split_idx = split(a, start, end)
        quick_sort(a, start, split_idx - 1)
        quick_sort(a, split_idx + 1, end)

# finds split position for quick sort
def split(a, start, end):
    i = start
    j = end - 1
    pivot = end
    while i < j:
        while i < end and a[i] < a[pivot]:
            print(f'Pushing the i index to the right: {a[i]} -> {a[i+1]}')
            i += 1
        while j > start and a[j] > a[pivot]:
            print(f'Pushing the j index to the left: {a[j]} <- {a[j-1]}')
            j -= 1
        if i < j:
            print(f'\nindex i is smaller than index j')
            swap(a, i, j)
        
    if a[i] > a[pivot]:
        print(f'\nThe pivot is smaller than number at index i')
        swap(a, i, pivot)
    return i

# swap i-th and j-th value of the list a
def swap(a, i, j):
    print(f"swapping {a[i]} with {a[j]}")
    a[i], a[j] = a[j], a[i]
    print(f"list after the swap: {a}\n")


print(f"Starting with a list: {arr}\n")
quick_sort(arr, 0, len(arr) - 1)
print(f'\nEnding with a list: {arr}')