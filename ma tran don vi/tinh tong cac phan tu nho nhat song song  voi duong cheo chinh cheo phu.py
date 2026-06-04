def sum_parallel_to_diagonals(matrix):
    n = len(matrix)
    min_elements = []
    
    # Tính các phần tử nhỏ nhất song song với đường chéo chính và đường chéo phụ
    for i in range(1, n-1):
        min_element_diagonal = min(matrix[i][:i] + matrix[i][i+1:])
        min_element_antidiagonal = min(matrix[i][n-i-1:n-1-i] + matrix[i][n-i:n-i+1])
        min_elements.append(min_element_diagonal)
        min_elements.append(min_element_antidiagonal)
    
    # Tính tổng các phần tử nhỏ nhất
    total = sum(min_elements)
    return total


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

# Tính tổng các phần tử nhỏ nhất song song với đường chéo chính và đường chéo phụ
total_sum = sum_parallel_to_diagonals(matrix)

# In kết quả
print("Tổng các phần tử nhỏ nhất song song với đường chéo chính và đường chéo phụ:", total_sum)
