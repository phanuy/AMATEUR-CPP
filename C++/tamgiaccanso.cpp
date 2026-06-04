#include <bits/stdc++.h>

using namespace std;

int main(){
	int n; cin >> n;
	for (int i =1; i<=n; i++){
		int dem = i;
		for ( int j=1; j<=n-i; j++){
			cout << " " << " ";
		}
		for (int j =1; j<=i-1; j++){
			cout << dem << " ";
			dem++;
		}
		cout << 2*i-1 << " ";
		int s = 2*i-2;
		for ( int j =1; j<=i-1;j++){
			cout << s << " ";
			--s;
		}
		cout << endl;
	}
}
