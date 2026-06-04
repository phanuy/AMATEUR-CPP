#include <iostream>

using namespace std;

int main(){
	int h,m;
	cin >> h >> m ;
	int rs = h * 60 + m;
	int rs2 = (24*60)-rs;
	cout << rs2;
}
