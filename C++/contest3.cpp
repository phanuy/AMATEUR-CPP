#include <iostream>
#include <iomanip>

using namespace std;

int main() {
    double n, tax, income_after_tax;

    // Nh?p giá tr? thu nh?p t? bàn phím
    cin >> n;

    // Tính toán s? ti?n thu? ph?i n?p
    if (n <= 5000000) {
        tax = n * 0.05;
    } else if (n <= 10000000) {
        tax = n * 0.10;
    } else if (n <= 18000000) {
        tax = n * 0.15;
    } else if (n <= 32000000) {
        tax = n * 0.20;
    } else if (n <= 52000000) {
        tax = n * 0.25;
    } else if (n <= 80000000) {
        tax = n * 0.30;
    } else {
        tax = n* 0.35;
    }

    // Tính thu nh?p sau thu?
    income_after_tax = n - tax;

    // In k?t qu?
    cout << fixed << setprecision(0);
    cout << "Thu nhap: " << income_after_tax << " VND" << endl;
    cout << "Thue: " << tax << " VND" << endl;

    return 0;
}
