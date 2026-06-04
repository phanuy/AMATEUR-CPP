#include<bits/stdc++.h>
typedef long long ll;
using namespace std;

int main(){
	ll n; cin >> n;
	int p; cin >> p;
	ll res = 0;
	for (ll i=p; i<=n; i*=p){
		res+=n/i;
	}
	cout << res;
}
