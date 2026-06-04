#include <bits/stdc++.h>

using namespace std;

int main(){
	long long n; cin >> n;
	int d=0;
	int s=0;
	if (n==0) cout << "0";
	else{
		while (n){
			s+=n%10;
			n/=10;
		}
		cout << s;
	}
}
