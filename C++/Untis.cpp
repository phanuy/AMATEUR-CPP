#include <bits/stdc++.h>

using namespace std;

int main(){
	int n; cin >> n;
	for (int i = 1; i<=n; i++){
		char dem1 = 'a'+i-1;
		char dem = 'A'+i-1;
		for (int j = 1; j<=n; j++){
			if (i%2==0){
				cout << dem1;
				dem1++;
			}
			else{
				cout << dem;
				dem++;
			}
		}
		cout << endl;
	}
}
