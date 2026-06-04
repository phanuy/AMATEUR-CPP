#include <bits/stdc++.h>

using namespace std;

int main(){
    int mod = 1e9+7;
    int n; cin >> n;
    if (n == 1 || n == 2) { // N?u n là 1 ho?c 2 thì tr? v? 1
        cout << 1 << endl;
        return 0;
    }
    long long f1 = 1, f2 = 1, fn;
    for (int i = 3; i <= n; i++){ // B?t d?u t? i = 3
        fn = (2 * f2 + 3 * f1) % mod;
        f1 = f2;
        f2 = fn;
    }
    cout << fn << endl;
    return 0;
}
