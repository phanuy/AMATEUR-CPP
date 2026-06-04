#include<bits/stdc++.h>

using namespace std;

int main(){
	int n; cin >> n;
	int a[n];
	int maxn = 1000000007;
	for (int i = 0; i<n; i++){
		cin >> a[i];
	}
	int l = 0, c = 0;
	for (int i = 0; i<n; i++){
		if (a[i]%2==0) c++;
		else l++;
	}
	cout << c << " " << l;	
}
