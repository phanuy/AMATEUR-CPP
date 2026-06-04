#include <bits/stdc++.h>

using namespace std;

bool nt(long long n){
	if (n<2) return false;
	else{
		for (int i=2; i<=sqrt(n);i++){
			if (n%i==0){
				return false;
			}
		}
		return true;
	}
}
bool csnt(int n){
	while(n){
		int r = n%10;
		if (r!=2&&r!=5&&r!=7&&r!=3){
			 return false;
		}
		n/=10;
	}
	return true;
}
int main(){
	int a,b; cin >> a >> b;
	int d=0;
	for (int i=a;i<=b;i++){
		if (nt(i)&&csnt(i)){
			d++;
		}
	}
	cout << d;
}

