#include <bits/stdc++.h>

using namespace std;

typedef long long ll;

bool fibo(ll n){
	ll f[100];
	f[0]=0;
	f[1]=1;
	for (int i = 2; i<=92; i++){
		f[i]=f[i-1]+f[i-2];
	}
	for (int i = 0; i<=92; i++){
		if (f[i]==n) return true;
	}
	return false;
}
int main(){
	int n; cin >> n;
	int d=0;
	for (int i = 1; i<=n; i++){
		ll x; cin >> x;
		if (fibo(x)){
			cout << x << " ";
			d=1;
		} 
	}
	if (d==0) cout << "NONE";
}
