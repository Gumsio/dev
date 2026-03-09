import numpy as np

arr = np.arange(10)
np.random.shuffle(arr)
arr = list(arr)

# selection sort
def selection_sort(a):
    for i in range(len(a)-1):
        print("New iteration")
        min_id = i
        for j in range(i+1, len(a)):
            if a[j] < a[min_id]:
                min_id = j
        print(f'The smallest value in the not-sorted part of the list: {a[min_id]}')
        swap(arr, i, min_id)
        
# swap i-th and j-th value of list a
def swap(a, i, j):
    print(f"swapping {a[i]} with {a[j]}")
    a[i], a[j] = a[j], a[i]
    print(f"list after the swap: {a}\n")

print(f"Starting with a list: {arr}")
selection_sort(arr)
print(f'Ending with a list: {arr}')