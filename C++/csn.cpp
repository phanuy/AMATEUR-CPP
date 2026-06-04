#include <iostream>
#include <algorithm>
#include <cmath>
using namespace std;

int main(){
	long long a,b,c,d; cin >> a >> b >> c >> d;
	int ans1 = b/a;
	if ((b*ans1)==c && (c*ans1)==d){
		cout << "YES";
	}
	else{
		cout << "NO";
	}
}
