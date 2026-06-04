def lasonguyento(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def lasohoanchinh(n):
    tonguoc = 1
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            tonguoc += i + n // i
    if n == tonguoc:
        return True
    return False

def demsonguyentosohoanchinh(arr, n):
    if n == 0:
        return 0, 0
    demsonguyento, demsohoanchinh = demsonguyentosohoanchinh(arr, n - 1)
    if lasonguyento(arr[n - 1]):
        demsonguyento += 1
    if lasohoanchinh(arr[n - 1]):
        demsohoanchinh += 1
    return demsonguyento, demsohoanchinh

arr =list(map(int,input().split()))
n = len(arr)
demsonguyento, demsohoanchinh = demsonguyentosohoanchinh(arr, n)
print("Số lượng số nguyên tố:", demsonguyento)
print("Số lượng số hoàn chỉnh:", demsohoanchinh)
