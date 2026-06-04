n=int(input())
a=[]
for i in range(n):
    k=int(input())
    a.append(k)
def fibo(number):
    if number <= 1:
        return number
    a, b = 0, 1
    position = 1
    while b < number:
        a, b = b, a + b
        position += 1
    if b == number:
        return position
    else:
        return -1
for i in a:
    print(fibo(i))
