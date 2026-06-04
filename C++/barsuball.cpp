#include<bits/stdc++.h>
using namespace std;
using ll = long long;

bool check(int a[], int n, int L, ll H){
	ll rs = 0;
	for (int i = 0; i<n; i++){
		if (a[i] > H){
			rs += a[i]-H;
		}
	}
	return rs>=L;
}
int main(){
	int n,l; cin >> n >> l;
	int a[n];
	for (int i = 0; i < n ; i++){
		cin >> a[i];
	}
	ll L = 0, R = *max_element(a,a+n);
	ll ans = -1;
	while (L<=R){
		ll m = (L+R)/2;
		if (check(a,n,L,m)){
			ans = m;
			L = m+1;
		}
		else{
			R = m-1;
		}
	}
	cout << ans;
}
	
