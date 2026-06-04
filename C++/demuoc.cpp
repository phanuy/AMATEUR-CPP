#include <bits/stdc++.h>

using namespace std;

int main(){
	int t; cin >> t;
	long long ans=1;
	for (int  i= 1; i<=t; i++){
		int p,e; cin >> p >> e;
		int mod = 1000000007;
		ans*=(e+1)%mod;
		ans%=mod;
	}
	cout << ans;
}
