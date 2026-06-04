def find_number_with_most_factors(numbers):
    max_factors = 0
    result = None

    for i in range(len(numbers)):
        current_number = numbers[i]
        factors_count = 0

        # Duyệt qua từng ước của current_number
        for j in range(len(numbers)):
            if numbers[j] != current_number and current_number % numbers[j] == 0:
                factors_count += 1

        # Kiểm tra số lượng ước của current_number
        if factors_count > max_factors:
            max_factors = factors_count
            result = current_number

    return result
input_sequence = list(map(int,input().split()))
result = find_number_with_most_factors(input_sequence)
print("Số có nhiều ước nhất với các ước của số đó là các số thuộc dãy đã cho là:", result)
