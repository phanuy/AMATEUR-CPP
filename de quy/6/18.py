def in_dao_nguoc(n):
    if n < 10:
        return str(n)
    else:
        return str(n % 10) + in_dao_nguoc(n // 10)

n = int(input())
so_dao_nguoc = int(in_dao_nguoc(n))
print("Số đảo ngược của", n, "là:", so_dao_nguoc)
