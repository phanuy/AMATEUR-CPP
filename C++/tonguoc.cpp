#include<bits/stdc++.h>

using namespace std;

int main(){
	int a = 100, b = 200;
	int *ptr1 = &a;
	int *ptr2 = &b;
	ptr1 = ptr2;
	*ptr1 = 10;
	*ptr2 = 20;
	cout << a << " " << b;
}
