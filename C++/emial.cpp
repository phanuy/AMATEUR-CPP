#include<bits/stdc++.h>

using namespace std;

int d[256];
int main(){
	string s;
	cin >> s;
	long long ans = s.length();
	for (char x : s) d[x]++;
	for (int i = 'a'; i<='z'; i++){
		if (d[i]){
			ans += (long long)d[i]*(d[i]-1)/2;
		}
	}
	cout << ans;
}

