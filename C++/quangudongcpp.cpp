#include <iostream>
#include <algorithm>
using namespace std;

int main(){
	int d1, d2, d3; cin >> d1 >> d2 >> d3;
	long long st1= d1 + d2 +d3;
	long long st2 = 2*d1 + 2*d2;
	long long st3 = 2*d2 + 2*d3;
	long long st4 = 2*d1 + 2*d3;
cout << min({st1,st2,st3,st4});
}
