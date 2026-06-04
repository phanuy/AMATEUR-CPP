def tim_so_lien_tiep(xau):
    so_lien_tiep = []
    current_number = ""

    for char in xau:
        if char.isdigit():
            current_number += char
        else:
            if current_number != "":
                so_lien_tiep.append(int(current_number))
                current_number = ""

    if current_number != "" and current_number!=0:
        so_lien_tiep.append(int(current_number))

    return so_lien_tiep

# Ví dụ sử dụng
xau = "G00101E11bin000Bik47dabE1"
cac_so_lien_tiep = tim_so_lien_tiep(xau)
print("Các số liên tiếp trong xâu:", cac_so_lien_tiep)
