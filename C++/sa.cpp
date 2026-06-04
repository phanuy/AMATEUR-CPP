#include<bits/stdc++.h>

using namespace std;

bool check(string s){
	int n = s.size();
	if (s[0]%2!=s[n-1]%2) return false;
	for (int i = 0; i <n; i++){
		int e = s[i] - '0';
		int m = s[i+1] - '0';
		if (abs(e-m)==3) return false;
		if (e=='2' && m=='8') return false;
	}
	return true;
}
int main(){
	int n; cin >> n;
	while(n--){
		string s;
		cin >> s;
		if (check(s)) cout << "YES" << endl;
		else cout << "NO" << endl;
	}
}



