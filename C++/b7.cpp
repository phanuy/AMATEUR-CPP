#include <iostream>

using namespace std;

int main(){
	int a, b;
	cin >> a >> b;
	int rs1 = (a/b)*b;
	cout << rs1 << " ";
	if (a%b==0) cout << a;
	else cout << (a/b+1)*b;
}
