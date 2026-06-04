#include<bits/stdc++.h>
using namespace std;
bool prime(int n){
	for (int i = 2; i<=sqrt(n); i++){
		if (n%i==0) return false;
	}
	return n>1;
}
vector<int> v;
vector<int> prime_list(vector<int> v){
	vector<int> res;
	for (int x:v){
		if (prime(x)){
			res.push_back(x);
		}
	}
	return res;
}

int main(){
    int n; cin >> n;
    vector<int> v(n);
    for (int i = 0; i<=n; i++){
    	int x; cin >> x;
    	v.push_back(x);
	}
    vector<int> res = prime_list(v);
    for (int i = 0; i!=res.size();i++){
    	cout << res[i];
	}
}
