#include <bits/stdc++.h>

using namespace std;

int main(){
	long long n; cin >> n;
	bool flag = false;
	if (n==0) cout << "29tech";
	else{
		while (n){
			if (n%10%2==0) flag=true;
		n/=10;
		}
		if (flag==false) cout << "28tech";
		else cout << "29tech";
	}
}
