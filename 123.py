def remove_duplicate_digits(N):
    N_str = str(N)
    result = ""
    for digit in N_str:
        if digit not in result:
            result += digit
    return int(result)

def find_triplets(N):
    digits = str(N)
    triplets = []
    for i in range(len(digits)):
        a = int(digits[i])
        for j in range(i+1, len(digits)):
            b = int(digits[j])
            c = a - b
            if c >= 0 and c != a and c != b and str(c) in digits:
                triplet = str(a) + str(b) + str(c)
                triplets.append(triplet)
    return triplets

N = int(input("Nhap so N: "))
N_after_removal = remove_duplicate_digits(N)
print(f"So N sau khi xoa la: {N_after_removal}")
triplets = find_triplets(N_after_removal)
if len(triplets) > 0:
    print("Bo ba so can tim la:", ", ".join(triplets))
else:
    print("KHONG CO")
