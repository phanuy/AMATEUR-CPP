def find_number_of_champions(scores):
    max_score = max(scores)
    count = scores.count(max_score)
    return count


# Đọc dữ liệu từ file đầu vào
with open('TSGN.INP', 'r') as f:
    lines = f.readlines()
    N = int(lines[0])
    scores = list(map(int, lines[1].split()))

# Tìm số lượng thí sinh có khả năng vô địch
number_of_champions = find_number_of_champions(scores)

# Ghi kết quả vào file đầu ra
with open('TSGN.OUT', 'w') as f:
    f.write(str(number_of_champions))
