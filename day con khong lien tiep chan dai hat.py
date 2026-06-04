def find_longest_even_subsequence(nums):
    n = len(nums)
    dp = [0] * n  # Mảng dp để lưu độ dài của dãy con chẵn không liên tiếp có độ dài lớn nhất tại mỗi vị trí

    # Xử lý trường hợp ban đầu
    dp[0] = 1 if nums[0] % 2 == 0 else 0
    max_len = dp[0]

    # Duyệt qua từng phần tử trong dãy số và tính độ dài của dãy con chẵn không liên tiếp lớn nhất tại mỗi vị trí
    for i in range(1, n):
        if nums[i] % 2 == 0:
            dp[i] = max(dp[j] for j in range(i - 1) if nums[j] % 2 == 0) + 1
        else:
            dp[i] = 0
        max_len = max(max_len, dp[i])

    # Tìm vị trí cuối cùng của dãy con chẵn không liên tiếp có độ dài lớn nhất
    last_index = dp.index(max_len)

    # Xác định dãy con chẵn không liên tiếp có độ dài lớn nhất
    subsequence = []
    for i in range(last_index, -1, -1):
        if dp[i] == max_len and nums[i] % 2 == 0:
            subsequence.append(nums[i])
            max_len -= 1

    # Đảo ngược dãy con chẵn không liên tiếp
    subsequence.reverse()

    return subsequence

# Ví dụ sử dụng
nums = [1, 2, 3, 4, 6, 8, 10, 11, 12, 14]
result = find_longest_even_subsequence(nums)
print("Dãy con chẵn không liên tiếp có độ dài lớn nhất:", result)
