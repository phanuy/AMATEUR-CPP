#include <bits/stdc++.h>

using namespace std;

int main(){
	long long n; cin >> n;
	int nt1 = 0, nt2=0, nt3=0, nt4=0;
	while (n){
		if (n%10==2) nt1++;
		else if (n%10==3) nt2++;
		else if (n%10==5) nt3++;
		else if (n%10==7) nt4++;
		n/=10;
	}
	if (nt1!=0) cout << "2 " << nt1 << endl;
	if (nt2!=0) cout << "3 " << nt2 << endl;
	if (nt3!=0) cout << "5 " << nt3 << endl;
	if (nt4!=0) cout << "7 " << nt4 << endl;
}
