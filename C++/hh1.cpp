#include <bits/stdc++.h>
using namespace std;

using ll = long long;

int main(){
	ll n; cin >> n;
	int c2 = 0, c3 = 0, c5 = 0, c7 = 0;
	ll lat = 0; // lat nguoc so n
	while(n){
		int r = n % 10;
		if(r == 2) ++c2;
		if(r == 3) ++c3;
		if(r == 5) ++c5;
		if(r == 7) ++c7;
		lat = lat * 10 + n % 10;
		n /= 10;
	}
	//tach tu cuoi cua lat => tach tu dau cua n
	//vi du n = 2223557 => lat = 7553222
	while(lat){
		int r = lat % 10;
		if(r == 2 && c2 != 0){
			cout << 2 << " " << c2 << endl;
		}
		if(r == 3 && c3 != 0){
			cout << 3 << " " << c3 << endl;
		}
		if(r == 5 && c5 != 0){
			cout << 5 << " " << c5 << endl;
		}
		if(r == 7 && c7 != 0){
			cout << 7 << " " << c7 << endl;
		}
		lat /= 10;
	}
}

