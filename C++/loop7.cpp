#include <bits/stdc++.h>

using namespace std;

int main(){
	long long n; cin >> n;
	int nt1 = 0, nt2=0, nt3=0, nt4=0;
	int c1=0, c2=0, c3=0, c4=0;
	while (n){
		if (n%10==2){
			nt1++;
			cout << n%10;
		} 
		else if (n%10==3){
			nt2++;
			cout << n%10;
		} 
		
		else if (n%10==5){
			nt3++;
			cout << n%10;
		}
		else if (n%10==7){
			nt4++;
			cout << n%10;
		} 
		n/=10;
	}
}
