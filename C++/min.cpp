#include<bits/stdc++.h>

using namespace std;

int main(){
	int n; cin >> n;
	int a[1005];
	for (int i = 0; i<n; i++){
		cin >> a[i];
	}
	int min = a[0];
	for (int i = 0; i<=n; i++){
		if (a[i]<min){
			min = a[i];
		}
	}
	for (int i = 0; i<n; i++){
		if (a[i]==min){
			cout << i+1 << " ";
		}
	}
	cout << endl;
	for (int i = n-1; i>=0; i--){
		if (a[i]==min){
			cout << i+1 << " ";
		}
	}
}
