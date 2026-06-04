#include<bits/stdc++.h>

using namespace std;
bool nt(int n){
	for (int i = 2; i<=sqrt(n); i++){
		if (n%i==0) return false;
	}
	return n>1;
}
int main(){
	int n; cin >> n;
	int a[n],d=0;
	double s=0;
	for (int i = 0; i<n; i++){
		cin >> a[i];
	}
	for (int i = 0; i<n; i++){
		if (nt(a[i])) a[i]=0;
		cout << a[i];
	}
}


