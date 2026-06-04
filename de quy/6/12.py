def kiem_tra_so_chan_le(n):
    if n == 0:
        return False
    else:
        i = n % 10
        if i % 2 == 0:
            return True
        else:
            return kiem_tra_so_chan_le(n // 10)

n = int(input("Nhập số nguyên dương n: "))
ket_qua = kiem_tra_so_chan_le(n)

if ket_qua:
    print("Số", n, "có chứa chữ số chẵn.")
else:
    print("Số", n, "không có chứa chữ số chẵn.")
