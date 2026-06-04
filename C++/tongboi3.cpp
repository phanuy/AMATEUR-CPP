#include <iostream>
#include <bits/stdc++.h>
using namespace std;

int main(){
	int n; cin >> n;
	long long s=0;
	for (int i = 3; i<=n; i+=3){
		s+=i;
	}
	cout << s;
}
