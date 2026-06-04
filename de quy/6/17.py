def tinh_so_tien_sau_n_nam(so_tien_gui, lai_suat, so_nam):
    if so_nam == 0:
        return so_tien_gui
    else:
        so_tien_lai_thang_truoc = tinh_so_tien_sau_n_nam(so_tien_gui, lai_suat, so_nam - 1)
        so_tien_lai_thang_hien_tai = so_tien_lai_thang_truoc * (lai_suat / 100)
        so_tien_sau_nam = so_tien_lai_thang_truoc + so_tien_lai_thang_hien_tai
        return so_tien_sau_nam

so_tien_gui = int(input())
lai_suat = 10
so_nam = int(input())

so_tien_sau_n_nam = tinh_so_tien_sau_n_nam(so_tien_gui, lai_suat, so_nam)
so_tien_sau_n_nam = round(so_tien_sau_n_nam, 2)
print("Số tiền có được sau", so_nam, "năm là:", format(so_tien_sau_n_nam, ','))
