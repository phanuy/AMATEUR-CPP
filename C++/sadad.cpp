#include <bits/stdc++.h>

using namespace std;

int main(){
	string s, t;
	getline(cin,s);
	getline(cin,t);
	stringstream ss(s);
	string w;
	string k;
	while (ss>>w){
		k+=w + " ";
	}
	for (auto &x:k) x = tolower(x);
	k[0] = toupper(k[0]);
	for (int i = 0; i < k.size();i++){
		if (k[i] == ' ') k[i+1] = toupper(k[i+1]);
	}
	for (int i = k.size()-1; i >=0; i--){
		if (!isupper(k[i])){
			k[i] = toupper(k[i]);
		}
		else{
			break;
		}
	}
	cout << k;
}
