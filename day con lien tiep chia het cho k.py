def tim_day_con_khong_giam_chia_het(arr):
    max_dai_hien_tai = 1
    max_dai = 1
    max_start_index = 0
    max_end_index = 0

    for i in range(1, len(arr)):
        if arr[i] >= arr[i-1]:
            max_dai_hien_tai += 1
        else:
            max_dai_hien_tai = 1

        if max_dai_hien_tai > max_dai:
            max_dai = max_dai_hien_tai
            max_start_index = i - max_dai + 1
            max_end_index = i

    if max_dai == 1:
        return -1
    else:
        return arr[max_start_index:max_end_index+1]


# Đọc dữ liệu từ tệp CAU03.INP
array=list(map(int,input().split()))

# Tìm dãy con không giảm có độ dài lớn nhất chia hết cho k
day_con_max = tim_day_con_khong_giam_chia_het(array)
if day_con_max == -1:
    print('-1')
else:
    print(day_con_max)
