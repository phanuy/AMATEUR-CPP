#include<bits/stdc++.h>

using namespace std;

int main(){
	int n; cin >> n;
	int m = n;
	int l = n;
	for (int i = 2; i<=sqrt(n); i++){
		if (n%i==0){
			cout << i << " ";
			while (n%i==0){
				n/=i;
			}
		}
	}
	if (n!=1) cout << n;
	cout << endl;
	for (int i = 2; i<=sqrt(m); i++){
		int sm = 0;
		if (m%i==0){
			while (m%i==0){
				++sm;
				m/=i;
			}
			cout << "(" << i << ", " <<  sm << ")" << " ";
		}
	}
	if (n!=1) cout << "(" << m << ", " <<  1 << ")";
	cout << endl;
	for (int i = 2; i<=sqrt(l); i++){
		int sm = 0;
		if (l%i==0){
			while (l%i==0){
				cout << i ;
				l/=i;
				if (l!=1) cout << " x ";
			}
		}
	}
	if (n!=1) cout << n;
}
