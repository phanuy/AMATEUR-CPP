#include<bits/stdc++.h>

using namespace std;

int main(){
	long long n; cin >> n;
	int d = 0, ts = - 1, ma= - 1;
	for (int i = 2; i<=sqrt(n);i++){
		if (n%i==0){
			int sm = 0;
			while (n%i==0){
				++sm;
				n/=i;
			}
			if (sm>ma){
				ma = sm;
				ts = i;
			}
		}
	}
	if (n!=1  && 1>ma){
		ts = n;
		ma = 1;
	}
	cout << ts << " " << ma;
}
