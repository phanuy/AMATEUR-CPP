#include<bits/stdc++.h>

using namespace std;

bool check(string s){
	vector<string> v = {"gmail.com","28tech.com.vn","yahoo.com","hotmail.com"};
	int pos = s.find("@");
    if (pos == 0 || pos == s.length() - 1) return false;
	string user = s.substr(0,pos);
	string domain = s.substr(pos+1);
	int cnt = count(s.begin(),s.end(),'@');
	if (cnt != 1) return false;
	if (find(v.begin(),v.end(),domain) == v.end()) return false;
	for (char x : user){
		 if (!isalnum(x) && x != '.' && x != '_') return false;
	}
	return true;
}
int main(){
	int t; cin >> t;
	while (t--){
		string s;
		cin >> s;
		if (check(s)) cout << "YES" << endl;
		else cout << "NO" << endl;
	}
}
