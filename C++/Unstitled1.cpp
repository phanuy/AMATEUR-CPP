#include<bits/stdc++.h>

using namespace std;
 
int main(){
	string s;
	string t;
	cin >> s >> t;
	map<char, int> mp;
	for (char x:s){
		mp[x]++;
	}
	bool ok = false;
	for (char x:t){
		if (mp[x]==0){
			ok = true;
		}
	}
	if (ok == false){
		cout << "29tech";
	}
	else{
		cout << "28tech";
	}
}
