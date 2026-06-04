#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, q;
    cin >> n >> q;
    vector<int> B(n);
    for (int i = 0; i < n; i++) cin >> B[i];

    // Lưu tất cả thao tác swap
    vector<pair<int,int>> swaps(q);
    for (int i = 0; i < q; i++) {
        int x, y;
        cin >> x >> y;
        swaps[i] = {x-1, y-1}; // trừ 1 nếu input là 1-based
    }

    // Thực hiện các swap ngược lại
    for (int i = q-1; i >= 0; i--) {
        swap(B[swaps[i].first], B[swaps[i].second]);
    }

    // In ra mảng A ban đầu
    for (int x : B) cout << x << " ";
    cout << endl;

    return 0;
}
