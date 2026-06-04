#include <iostream>
#include <algorithm>
#include <cmath>
using namespace std;

int main(){
	int a1,a2,a3,b1,b2,b3; cin >> a1 >> a2 >> a3 >> b1 >> b2 >> b3;
	int n; cin >> n;
	int sumcup = a1+a2+a3;
	int sumhc = b1+b2+b3;
	int kecup = (sumcup+5-1)/5;
	int kehc = (sumhc+10-1)/5;
	cout << kecup << kehc;
	int tongke = kecup+kehc;
	if (tongke<=n){
		cout << "YES";
	}
	else{
		cout << "NO";
	} 
}
