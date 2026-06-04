#include<bits/stdc++.h>

using namespace std;
int binary(int l, int r, int a[], int x){
	int res = -1;
	while (l<=r){
		int mid  = (l+r)/2;
		if (a[mid] > x){
			res = mid;
			r = mid-1;
		}
		else{
			l = mid + 1;
		}
	}
	return res;
}
int main(){
	int n; cin >> n;
	int m; cin >> m;
	int a[n]; int b[m];
	for (int i = 0; i<n ;i++){
		cin >> a[i];
	}
	for (int i = 0; i<m; i++){
		cin >> b[i];
	}
	sort(b,b+m);
	for (int i = 0; i<n; i++){
		int *pos = lower_bound(b,b+m,a[i]);
		if (pos-b==-1) cout << 0 << " ";
		else cout << (pos-b) << " ";
	}
}
