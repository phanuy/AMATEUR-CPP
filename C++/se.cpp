#include<bits/stdc++.h>

using namespace std;

int main(){
	int n; cin >> n;
	set<int> se;
	while(n--){
		int a; cin >> a;
		se.insert(a);
	}
	for (set<int>::iterator it = se.begin(); it!=se.end(); it++){
		cout << *it << " ";
	}
}
