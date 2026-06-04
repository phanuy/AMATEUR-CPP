#include<bits/stdc++.h>

using namespace std;

int main(){
	int n; cin >> n;
	for (int i = 0; i<=n; i+=3){
		cout << i << " ";
	}
	cout << endl;
	for (int  i = 1; i<=n; i*=2){
		cout << i << " ";
	}
	cout << endl;
	cout << (n/17+1)*17 << endl;
	cout << (n/7)*7 << endl;
	int kc = 0;
	for (int i = 1; i<=n; i++){
		cout << i << " ";
		i+=kc;
		kc+=1;
	}
}
