#include<bits/stdc++.h>

using namespace std;
int n, k,a[100005];
bool check(int m, int k){
	long long sum = 0;
	int use = 0;
	for (int i = 0; i < n; i++){
		sum+=a[i];
		if (sum > m){
			use++;
			sum = a[i];
		}
	}
	return use <= k;
}
int main(){
	int n, k; cin >> n >> k;
	for (int i = 0; i < n; i++) cin >> a[i];
	long long l = *max_element(a.begin(), a.end());
    long long r = accumulate(a.begin(), a.end(),0ll);
	int res = -1;
	while (l <= r){
		int m = (l+r)/2;
		if (check(m,k)){
			res = m;
			r = m-1;
		}
		else l = m+1;
	}
	cout << res;
}
