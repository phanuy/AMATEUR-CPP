#include <bits/stdc++.h>

using namespace std;

int main(){
	int n; cin >> n;
	double s =0;
	for (int i = 0; i<n; i++){
		long long gt = 1;
		for (int j =1; j<=i; j++){
			gt*=j;
		}
		s+=1.0/gt;
	}
	cout << fixed << setprecision(4) << s;
}
