#include <bits/stdc++.h>
typedef long long ll;
using namespace std;

// Hàm ki?m tra s? nguyên t?
bool is_prime(int n) {
    if (n < 2) return false;
    for (int i = 2; i * i <= n; i++) {
        if (n % i == 0) return false;
    }
    return true;
}

bool check(int n) {
    int digits = 0;
    int reverse_n = 0;
    int original_n = n;

    while (n != 0) {
        digits++;
        reverse_n = reverse_n * 10 + n % 10;
        n /= 10;
    }

    int mid = digits / 2;
    int first_half = 0, second_half = 0;
    int i = 0;

    n = original_n;
    while (n != 0) {
        i++;
        if (i <= mid) {
            first_half += n % 10;
        } else {
            second_half += n % 10;
        }
        n /= 10;
    }
    return is_prime(first_half + second_half);
}

int main() {
    int k;
    cin >> k;
    for (int i = 10; i <k; i++) {
        if (check(i)) {
            cout << i << " ";
        }
    }
    return 0;
}
