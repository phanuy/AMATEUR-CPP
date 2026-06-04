def max_sum_nonadjacent(nums):
    if not nums:
        return 0

    n = len(nums)
    dp = [0] * (n + 1)
    dp[1] = nums[0]

    for i in range(2, n + 1):
        dp[i] = max(dp[i - 1], dp[i - 2] + nums[i - 1])

    return dp[n]

# Ví dụ sử dụng
nums = [2, 4, 6, 8]
max_sum = max_sum_nonadjacent(nums)
print(max_sum) # Kết quả: 12
