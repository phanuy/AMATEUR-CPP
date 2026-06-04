#include<bits/stdc++.h>

using namespace std;

int main(){
	int n; cin >> n;
	int a[5000];
	int maxn = 1000000007;
	for (int i = 0; i<n; i++){
		cin >> a[i];
	}
	long long s=1;
	for (int i = 0; i<n; i++){
		s*=a[i]%maxn;
		s%=maxn;
	}
	cout << s;
}
