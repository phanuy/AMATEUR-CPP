def dem(a, b, v):
    # Số ngày cần thiết để ốc sên lên tới ngọn cây
    days = 0
    # Tổng quãng đường ốc sên đã đi được
    distance = 0

    while distance < v:
        days += 1
        distance += a

        if distance >= v:
            break

        distance -= b

    return days, distance
a,b,v=map(int,input().split())
print(dem(a,b,v))
