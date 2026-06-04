#include <iostream>

using namespace std;

int main(){
	char c; cin >> c;
	if (c=='u' || c=='e' || c=='o' || c=='a' || c=='i') {
		 cout << (char)(c-32);
	}
	else if (c=='U' || c=='E' || c=='O' || c=='A' || c=='I'){
		cout << c;
	}
	else{
		cout << c+0;
	}
}
