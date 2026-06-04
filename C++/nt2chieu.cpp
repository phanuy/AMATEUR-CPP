#include<bits/stdc++.h>

using namespace std;
int a[500][500];
int main(){
	int n,m; cin >> n; 
	for (int i = 0; i<n; i++){
		for (int j = 0; j<n; j++){
			cin >> a[i][j];
		}
	}
	int d = 0;
	for (int i = 0; i<n; i++){
		swap(a[i][i],a[i][n-i-1]);
	}
	for (int i = 0; i<n; i++){
		for (int j = 0; j<n; j++){
			cout << a[i][j] << " ";
		}
		cout << endl;
	}
}
