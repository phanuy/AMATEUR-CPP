#include <iostream>

using namespace std;

int main(){
	int n; cin >> n;
	long long sum = (n*(n+1))/2;
	int rs = sum%10;
	if (rs==2 || rs==3 || rs==5 || rs==7){
		cout << "28tech";
	}
	else{
		cout << "29tech";
	}
}
