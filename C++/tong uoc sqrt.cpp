#include <bits/stdc++.h>

using namespace std;

int main(){
	long long n; cin >> n;
	int s=0;
	for (int i = 1; i<=sqrt(n); i++){
		if (n%i==0){
			s+=i;
			if (i!=n/i) s+=n/i;
		}
	}
	cout << s;
}
