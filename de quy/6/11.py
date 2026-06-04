def timchusodautien(n):
    n = abs(n)
    if n < 10:
        return n
    else:
        return timchusodautien(n // 10)

n = int(input())
chusodautien = timchusodautien(n)
print("Chữ số đầu tiên:", chusodautien)
