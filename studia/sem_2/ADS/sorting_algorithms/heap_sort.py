import numpy as np

arr = np.arange(10)
np.random.shuffle(arr)
arr = list(arr)

# heap sort
def heap_sort(a):
    for i in range((len(a)-2)//2, -1, -1):
        print(f'\nHeapifying the array')
        print(f'Now {a[i]} is the parent')
        sift_down(a, i, len(a))
    
    for end in range(len(a)-1, 0, -1):
        print(f'Swappin first and last entry in array {a[0]} <-> {a[-1]}')
        swap(a, 0, end)
        print(f'\nNext iteration')
        print(f'Now {a[0]} is the parent')
        sift_down(a, 0, end)

# sift down element of a list
def sift_down(a, root_idx, upper):
    while True:
        l_child_idx = 2*root_idx + 1
        r_child_idx = 2*root_idx + 2

        # checks number of children
        if max(l_child_idx, r_child_idx) < upper:                           # 2 children
            print(f'Current parent = {a[root_idx]} has 2 children: left = {a[l_child_idx]} and right = {a[r_child_idx]}')
            if a[root_idx] >= max(a[l_child_idx], a[r_child_idx]): break
            elif a[l_child_idx] > a[r_child_idx]:
                print(f'Swappin parent with left child {a[root_idx]} <-> {a[l_child_idx]}')
                swap(a, root_idx, l_child_idx)
                root_idx = l_child_idx
            else:
                print(f'Swappin parent with right child {a[root_idx]} <-> {a[r_child_idx]}')
                swap(a, root_idx, r_child_idx)
                root_idx = r_child_idx

        elif l_child_idx < upper:                                           # 1 child (left only)
            print(f'Current parent has only 1 child = {a[l_child_idx]}')
            if a[l_child_idx] > a[root_idx]:
                print(f'Swappin parent with its only child {a[root_idx]} <-> {a[l_child_idx]}')
                swap(a, root_idx, l_child_idx)
                root_idx = l_child_idx
            else: break

        else:                                                               # no children
            print(f'Current parent {a[root_idx]} has no children')
            break


# swap i-th and j-th value of the list a
def swap(a, i, j):
    print(f"swapping {a[i]} with {a[j]}")
    a[i], a[j] = a[j], a[i]
    print(f"list after the swap: {a}\n")


print(arr)
heap_sort(arr)
print(arr)