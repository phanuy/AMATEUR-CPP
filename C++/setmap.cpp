#include<bits/stdc++.h>

using namespace std;

int main(){
	int n; cin >> n;
	set<char> se;
	while(n--){
		char a; cin >> a;
		if (isalpha(a)){
			se.insert(char(tolower(a)));
		}
	}
	cout << se.size() << endl;
	for (set<char>::iterator it = se.begin(); it!=se.end(); it++){
		cout << *it << " ";
	}
}

