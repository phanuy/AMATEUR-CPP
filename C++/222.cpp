#include<bits/stdc++.h>

using namespace std;
int rs(string s){
	int cnt = 0;
	set<int> se;
	for (int i = 0; i < s.size(); i++){
		if ('A' <= s[i] <= 'Z'){
			se.insert(s[i]);
		}
	}
	for (auto x : se) cout << x <<  " ";
}
int main(){
	string s;
	getline(cin,s);
	stringstream ss(s) ;
	string w;
	string d;
	while (ss>>w){
		d+=w;
	}
	cout << d;
	cout << rs(d);
}
