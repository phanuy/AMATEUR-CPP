#include <iostream>

using namespace std;

int main(){
	int a,b,c;
	cin >> a >> b >>c;
		if ((a + b) > c && (a + c) > b && (b + c )> a && (a>0 && b>0 && c>0))
		{
			if (a==b && b==c) cout << "1";
			else if (a==c || a==b || c==b ) cout << "2";
			else if (a*a==(b*b+c*c) || b*b==(c*c+a*a) || c*c==(a*a+b*b)) cout << "3";
		}
		else cout << " INVALID";
}
