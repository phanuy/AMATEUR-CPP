#include<bits/stdc++.h>
#define int long long
using namespace std;

main(){
    int x, a,b,c,d; cin >> x >> a >> b >> c >> d;
    if (x>=0 && x<=50) cout << 50*x6+(x-50)*b;
    else if (x>=51 && x<=100) cout << b;
    else if (x>=101 && x<=150) cout << c;
    else if (x>=151) cout << d;
}
