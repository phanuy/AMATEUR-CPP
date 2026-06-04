#include<bits/stdc++.h>
typedef long long ll;
using namespace std;
int mod = 1e9+7;
int main(){
	ll n; cin >> n;
	int p=5;
	ll res = 0;
	for (ll i=p; i<=n; i*=p){
		res+=n/i;
		res%=mod;
	}
	cout << res;
}

