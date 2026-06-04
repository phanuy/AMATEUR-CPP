#include <iostream>
#include <iomanip>
using namespace std;

int main(){
	int n; cin >> n;
	int dem = 0;
	int dem1 = 0;
	for (int i = 0; i<n; i++){
		char kytu;
		cin >> kytu;
		if (kytu=='C') ++dem;
		else if (kytu=='+') ++dem1;
	}
if (dem>=1 && dem1>=2) cout << "YES";
else cout << "NO";
}
