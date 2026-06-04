#include <iostream>

using namespace std;

int main(){
	int n,m; cin >> n >> m;
	int minstep = (minstep + m - 1)/m*m;
	int rs = (minstep/m+1)*m;
	if (rs<=n) cout << rs;
	else if (rs>n) cout << -1;
}
