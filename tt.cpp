#include <iostream>
#include <vector>
#include <cmath>
using namespace std;

bool nt(int n) {
    if (n < 2) return false; // S? nh? hon 2 không ph?i là s? nguyên t?
    for (int i = 2; i <= sqrt(n); i++) {
        if (n % i == 0) return false; // Ki?m tra s? nguyên t?
    }
    return true;
}

int main() {
    int n; 
    cin >> n; // Nh?p s? b? ba
    vector<int> a; // Kh?i t?o vector r?ng

    // Ð?c các b? ba
    while (n--) {
        int x, y, z;
        cin >> x >> y >> z; // Nh?p b? ba
        if (nt(x + y + z)) { // Ki?m tra t?ng
            a.push_back(x);
            a.push_back(y);
            a.push_back(z);
        }
    }

    // In k?t qu? theo th? t? ngu?c
    if (a.empty()) {
        cout << "28tech" << endl; // Không có b? nào
    } else {
        for (int i = a.size() - 1; i >= 0; i--) {
            cout << a[i] << " "; // In t?ng s?
        }
        cout << endl; // Xu?ng dòng sau khi in xong
    }

    return 0;
}
