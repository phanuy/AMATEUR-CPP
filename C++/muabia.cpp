#include <bits/stdc++.h>

using namespace std;

int main(){
	int n; cin >> n;
	int bia = n/28;
	int vo = bia;
	while (vo>=3){
		int res = vo/3; // 7=2
		bia += res; // 9
		vo = vo%3+res;
	}
	cout << bia;
}

