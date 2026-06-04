#include<bits/stdc++.h>

using namespace std;

int main(){
	long long n, k; cin >> n >> k;
	long long a[n];
	for (int i = 0; i < n; i++) cin >> a[i];
	int d = 0;
	sort(a,a+n);
	for (int i = 0; i < n; i++){
		int pos1 = lower_bound(a,a+i,a[i]-k)-a;
		int pos2 = upper_bound(a,a+i,a[i]-k)-a;
		pos2--;
		d+=(pos2-pos1)+1;
	}
	cout << d;
}

