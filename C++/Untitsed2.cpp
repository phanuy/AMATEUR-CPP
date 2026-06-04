#include<bits/stdc++.h>

using namespace std;

int main(){
	int n,m; cin >> n >> m;
	map<int,int> mp;
	while (n--){
		int a; cin >> a;
		mp[a]=1;
	}
	while(m--){
		int b; cin >> b;
		if (mp[b]==1){
			mp[b]++;
		}
		else{
			mp[b]=1;
		}
	}
	for (map<int,int>::iterator it = mp.begin(); it!=mp.end(); it++){
		if (it->second == 1){
			cout << it->first << " ";
		}
	}
}

