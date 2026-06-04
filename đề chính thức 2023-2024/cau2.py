def represent_as_fibonacci_sum(n):
    sequence = [0, 1]
    fib_sum = 1
    fib_terms = []

    # Tìm số Fibonacci lớn nhất nhỏ hơn hoặc bằng n
    while fib_sum <= n:
        fib_terms.append(fib_sum)
        sequence.append(fib_sum)
        fib_sum = sequence[-1] + sequence[-2]

    # Biểu diễn n thành tổng các số Fibonacci
    fib_representation = []
    while n > 0:
        largest_fib = fib_terms.pop()
        if largest_fib <= n:
            fib_representation.append(largest_fib)
            n -= largest_fib

    return fib_representation

n = int(input("Nhập số nguyên dương n: "))
fib_representation = represent_as_fibonacci_sum(n)
print("Biểu diễn của", n, "như tổng các số Fibonacci khác nhau là:")
print(fib_representation)
