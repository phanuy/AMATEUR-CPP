#include<bits/stdc++.h>

using namespace std;

int main(){
	int n; cin >> n;
	int a[5000];
	for (int i = 1; i<=n; i++){
		cin >> a[i];
	}
	for (int i = 1; i<=n; i++){
		cout << a[i] << " ";
	}
	cout << endl;
	for (int i=n; i>=0; i--){
		cout << a[i] << " ";
	}
}
