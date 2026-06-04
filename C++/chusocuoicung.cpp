#include <bits/stdc++.h>

using namespace std;

int main(){
	int n,m,k; cin >> n >> m >> k;
	int mod = pow(10,k);
	long long gt = 1;
	for (int i = 1; i<=m; i++){
		gt*=n%mod;
		gt%=mod;
	}
	cout << gt;
}
