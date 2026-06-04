#include<bits/stdc++.h>

using namespace std;

int main(){
	int m; cin >> m;
	vector<int> v(m);
	for(int i = 0; i < m; i++) cin >> v[i];
		int n; cin >>n;
	while (n--){
		int tt; cin >> tt;
		if (tt==1){
			int pos, val; cin >> pos >> val;
			v.insert(v.begin()+pos,val);
		}
		else if(tt==2){
			int k; cin >> k;
			v.erase(v.begin()+k);
			;
		}
	}
	for (vector<int>::iterator it=v.begin(); it!=v.end();it++){
		cout << *it << " ";
	}
}
