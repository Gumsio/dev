t = int(input())
for test in range(t):
    n, k = [int(x) for x in input().split()]
    points = [(int(x), i) for i, x in enumerate(input().split())]
    points.sort()
    
    ans = {}
    # finding k-th closest number
    for idx in range(n):
        num = points[idx][0]
        l_idx, r_idx = idx, idx
        k_closest = idx
        k_diff = 0
        # searching through the range of k smaller and k bigger numbers
        for _ in range(0, k):
            # setting differences as high as possbile
            l_diff = 10**10
            r_diff = 10**10
            if (l_idx - 1 >= 0):
                l_diff = abs(num - points[l_idx - 1][0])
            if (r_idx + 1 < n):
                r_diff = abs(num - points[r_idx + 1][0])
            if (l_diff <= r_diff):
                # left number is closer
                l_idx -= 1
                k_diff = l_diff
            else:
                # right number is closer
                r_idx += 1
                k_diff = r_diff
        # storing at original position (before sorting)
        ans[points[idx][1]] = k_diff
    
    # printing
    for idx in range(n):
        print(ans[idx], end=" ")
    
    print("\n", end="")
            
        
    
        