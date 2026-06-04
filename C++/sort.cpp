#include<bits/stdc++.h>

using namespace std;

int main(){
	int n; cin >> n;
	long long a[n];
	for (int i = 0; i < n; i ++){
		cin >> a[i];
	}
	long long f[n];
	for (int i = 0; i < n; i++){
		if (i == 0) f[0] = a[0];
		else{
			f[i] = f[i-1]+a[i];
		}

	}
	for (int i = 0; i<n; i++){
		cout << f[i] << " ";
	}
}

