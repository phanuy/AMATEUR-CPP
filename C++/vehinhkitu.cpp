#include <bits/stdc++.h>

using namespace std;

int main(){
	int n; cin >> n;
	int s = 65;
	for (int i = 1; i<=n; i++){
		for (int j = 1; j<=i; j++){
			cout << char(s) << " ";
		}
		s++;
		cout << endl;
	}
}
