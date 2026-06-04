#include <iostream>
#include <iomanip>
using namespace std;

int main(){
	int a,b; char x; cin >> a >> b >> x;
	switch(x) {
		case '+':
			cout << a << " + "<< b <<" = " << a+b;
			break;
		case '-':
			cout << a << " - "<<b << " = " << a-b;
			break;
		case '*':
			cout << a << " * "<<b <<" = " << a*b;
			break;
		case '/':
			cout << a << " / "<<b <<" = " << fixed << setprecision(2) << (double)a/b;
			break;
		case '%':
			cout << a << " % "<<b <<" = " << a%b;
			break;
	}
}
