#include <bits/stdc++.h>
typedef long long ll;
using namespace std;

int main(){
	ll n; cin >> n;
	for (int i = 2; i<=sqrt(n); i++){
		if (n%i==0){
			int sm = 0;
			while (n%i==0){
				sm++;
				n/=i;
			}
			cout << i << "^" << sm;
			if (n!=1) cout << " * ";
		}
	}
	if (n!=1) cout << n << "^1";
}
