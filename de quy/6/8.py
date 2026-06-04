def tim_min_max(arr, n):
    if n == 1:
        return arr[0], arr[0]
    else:
        min_prev, max_prev = tim_min_max(arr, n-1)
        min_curr = min(min_prev, arr[n-1])
        max_curr = max(max_prev, arr[n-1])
        return min_curr, max_curr

n=int(input())
arr=list(map(int,input().split())))(
min_value, max_value = tim_min_max(arr, n)
print("MIN =", min_value)
print("MAX =", max_value)
