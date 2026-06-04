#include<bits/stdc++.h>

using namespace std;

int main(){
	int n; cin >> n;
	vector< pair<char,int> > v;
	vector<char> a(n);
	for (int i = 0; i<n; i++){
		cin >> a[i];
	}
	for (int i = 0; i<n; i++){
		bool ok = false;
		for (int j = 0; j<v.size(); j++){
			if (a[i]==v[j].first){
				v[j].second++;
				ok = true;
				break;
			}
		}
		if (ok==false){
			v.push_back({a[i],1});
		}
	}
	for (auto x:v){
		cout << x.first << " " << x.second << "\n";
	}	
}
