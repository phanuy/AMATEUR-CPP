#include<bits/stdc++.h>

using namespace std;
int main(){
	int n; cin >> n;
	set<int> se;
	while(n--){
		int a; cin >> a;
		se.insert(a);
	}
	int t; cin >> t;
	while(t--){
		int tt; cin >> tt;
		if (tt == 1){
			int x; cin >> x;
			se.insert(x);
		}
		else if (tt==2){
			auto it = se.find(x);
			if (it != se.end()){
				se.erase(it);
			}
		}
		else if (tt==3){
			int x; cin >> x;
			auto it = se.lower_bound(x);
			if (it != se.end()){
				cout << *it;
			}
			else{
				cout << "-1'"
			}
		}
		else{
			int  x; cin >> x;
			if (x<se.begin()) cout << "-1";
			else{
				auto it = se.upper_bound(x);
				--it;
				cout << *it;
			}
		}
	}
}
