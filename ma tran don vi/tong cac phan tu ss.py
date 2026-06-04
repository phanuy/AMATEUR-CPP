def print_parallel_elements(matrix):
    n = len(matrix)

    # In các phần tử song song với đường chéo chính
    print("Các phần tử song song với đường chéo chính:")
    for i in range(n):
        print(matrix[i][i], end=" ")

    # In các phần tử song song với đường chéo phụ
    print("\nCác phần tử song song với đường chéo phụ:")
    for i in range(n):
        print(matrix[i][n-1-i], end=" ")

# Nhập kích thước ma trận từ người dùng
n = int(input("Nhập kích thước ma trận (n): "))

# Nhập các phần tử của ma trận từ người dùng
print("Nhập các phần tử của ma trận:")
matrix = []
for i in range(n):
    row = []
    for j in range(n):
        element = int(input(f"Nhập phần tử [{i}][{j}]: "))
        row.append(element)
    matrix.append(row)

# In các phần tử song song với đường chéo chính và đường chéo phụ
print_parallel_elements(matrix)
