def fibonaci(n):
    if n <= 0:
        return 0
    fibonacci = [0, 1]  # Lưu trữ dãy Fibonacci
    s = 1  # Biến tổng, khởi tạo với giá trị của F0
    while fibonacci[-1] + fibonacci[-2] <= n:
        fibo= fibonacci[-1] + fibonacci[-2]
        fibonacci.append(fibo)
        s+=fibo
    return s
n=int(input())
print("Tổng dãy Fibonacci từ 0 đến", n, "là:", fibonaci(n))
