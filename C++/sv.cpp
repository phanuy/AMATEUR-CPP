#include<bits/stdc++.h>

using namespace std;

int main(){
	int n; cin >> n;
	map<string,string> mp;
	for (int i = 0; i<n; i++){
		string msv,ten;
		cin >> msv;
		cin.ignore();
		getline(cin,ten);
		mp[msv]=ten;
	}
	int q; cin >> q;
	while(q--){
		string msv;
		cin >> msv;
		if (mp.count(msv)!=0){
			cout << mp[msv] << endl;
		}
		else cout << "NOT FOUND" << endl;
	}
}
