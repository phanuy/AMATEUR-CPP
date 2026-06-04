#include <iostream>
#include <string>
#include <vector>

bool is_beautiful_number(int n) {
    std::string num_str = std::to_string(n);
    int length = num_str.length();

    // Check if the number of digits is odd
    if (length % 2 == 0) {
        return false;
    }

    // Find the index of the middle digit
    int mid_index = length / 2;
    char mid_digit = num_str[mid_index];

    // Check if any digit is greater than the middle digit
    for (int i = 0; i < length; i++) {
        if (num_str[i] > mid_digit) {
            return false;
        }
    }

    return true;
}

std::string find_beautiful_numbers(int a, int b) {
    std::vector<int> beautiful_numbers;

    for (int i = a; i <= b; i++) {
        if (is_beautiful_number(i)) {
            beautiful_numbers.push_back(i);
        }
    }

    if (beautiful_numbers.empty()) {
        return "28tech";
    }

    std::string result = "";
    for (int num : beautiful_numbers) {
        result += std::to_string(num) + " ";
    }
    result.pop_back();  // Remove the trailing space
    return result;
}

int main() {
    std::cout << find_beautiful_numbers(1, 1000) << std::endl;
    return 0;
}
