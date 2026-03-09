import numpy as np

arr = np.arange(10)
np.random.shuffle(arr)
arr = list(arr)

# bubble sort
def bubble_sort(a):
    sorted = False
    while not sorted:
        print("New iteration")
        sorted = True
        for i in range(1, len(a)):
            if a[i] < a[i-1]:
                swap(a, i, i-1)
                sorted = False
        
# swap i-th and j-th value in list a
def swap(a, i, j):
    print(f"swapping {a[i]} with {a[j]}")
    a[i], a[j] = a[j], a[i]
    print(f"list after the swap: {a}\n")

print(f"Starting with a list: {arr}")
bubble_sort(arr)
print(f'Ending with a list: {arr}')