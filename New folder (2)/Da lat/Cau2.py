def ganh(n):
    num_str = str(n)
    length = len(num_str)
    ma=0
    # Kiểm tra số chữ số
    if length < 3:
        return False
    for i in range(1,length):
        for j in range(length-1,-1,-1):
            if num_str[i]==num_str[j]:
                ma=length-i
                break
    return ma
n=int(input())
print(ganh(n))
