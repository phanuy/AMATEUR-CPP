#include<bits/stdc++.h>

using namespace std;

int a[1000000], d[1000000]; 
int main(){
	int n,q; cin >> n >> q;
	for (int i = 0; i < n; i++) cin >> a[i];
	for (int i = 0; i < n; i++){
		if (i==0){
			d[i]=a[i];
		}
		else d[i] = a[i] - a[i-1];
	}
	while (q--){
		int l, r, k; cin >> l >> r >> k;
		d[l]+=k;
		d[r+1]-=k;
	}
	long long f[n];
	for (int i = 0; i < n; i ++){
		if (i==0) f[i] = d[i];
		f[i] = f[i-1] + d[i];
		cout << f[i] << " ";
	}	
}

