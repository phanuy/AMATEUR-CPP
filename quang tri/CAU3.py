def count_subarrays_with_sum_divisible_by_d(arr, d):
    n = len(arr)
    DP = [0] * d
    count = 0
    prefix_sum = 0

    DP[0] = 1
    for i in range(n):
        prefix_sum += arr[i]
        mod = prefix_sum % d
        count += DP[mod]
        DP[mod] += 1

    return count

# Example usage:
arr = [1, 2, 3, 4, 5]
d = 3
result = count_subarrays_with_sum_divisible_by_d(arr, d)
print("Number of subarrays with sum divisible by", d, ":", result)
