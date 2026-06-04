#include <iostream>

int findSumOfMultiplesOf28LessThanOrEqualToN(int N) {
    int k_max = N / 28;
    return 28 * (k_max * (k_max + 1)) / 2;
}

int main() {
    int N;
    std::cout << "Nh?p s? N: ";
    std::cin >> N;

    int result = findSumOfMultiplesOf28LessThanOrEqualToN(N);

    std::cout << "T?ng các b?i s? c?a 28 nh? hon ho?c b?ng " << N << " là: " << result << std::endl;

    return 0;
}
