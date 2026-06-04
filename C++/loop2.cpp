#include <bits/stdc++.h>

using namespace std;

int main(){
	long long n; cin >> n;
	if (n==0) cout << "NEGATIVE";
	else{
		long long sum=0;
		while (n){
			if (n%10%2==0){
				sum+=n%10;
			}
		n/=10;
		}
		cout << sum;
	}
}
