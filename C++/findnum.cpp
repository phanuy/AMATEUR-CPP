#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 1e5+5;
int a[maxn];
main(){
	int n, q; cin >> n >> q;
	for (int i = 0; i < n; i++) cin >> a[i];
	while(q--){
		int x; cin >> x;
		cout << *upper_bound(a,a+n,x) << endl;
	}
}
