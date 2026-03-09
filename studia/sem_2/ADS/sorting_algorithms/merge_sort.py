import numpy as np

arr = np.arange(10)
np.random.shuffle(arr)
arr = list(arr)

# merge sort
def merge_sort(a):
    if len(a) > 1:
        sub_left, sub_right = split_merge(a)

        # recursive part
        merge_sort(sub_left)
        merge_sort(sub_right)

        # merging part
        merge(a, sub_left, sub_right)


# spliting list a in half for merge sort
def split_merge(a):
    n = len(a)
    l, r = a[:n//2], a[n//2:]
    print(f"We splited {a} into -> {l} and {r}")
    return l, r

# merge 2 sorted lists (l, r) into 1 sorted list (a)
# merge(main list, left sublist, right sublist)
def merge(a, l, r):     
    a_idx, l_idx, r_idx = (0, 0, 0)
    print(f"\nNow we merge {l} and {r}")

    while l_idx < len(l) and r_idx < len(r):
        if l[l_idx] < r[r_idx]:
            a[a_idx] = l[l_idx]
            print(f'Adding {a[a_idx]} to the sorted list -> {a}')
            l_idx += 1
            a_idx += 1
        else:
            a[a_idx] = r[r_idx]
            print(f'Adding {a[a_idx]} to the sorted list -> {a}')
            r_idx += 1
            a_idx += 1

    while l_idx < len(l):
        a[a_idx] = l[l_idx]
        print(f'Adding {a[a_idx]} to the sorted list -> {a}')
        l_idx += 1
        a_idx += 1

    while r_idx < len(r):
        a[a_idx] = r[r_idx]
        print(f'Adding {a[a_idx]} to the sorted list -> {a}')
        r_idx += 1
        a_idx += 1

print(f"Starting with a list: {arr}\n")
merge_sort(arr)
print(f'\nEnding with a list: {arr}')
