#include <iostream>

using namespace std;

int main(){
	int x; cin >> x;
	int rs1 = x%100;
	int rs2 = ((rs1%10)+6)%10;
	if (rs2==0) cout << "GIAP ";
	else if (rs2==1) cout << "AT ";
	else if (rs2==2) cout << "BINH ";
	else if (rs2==3) cout << "DINH ";
	else if (rs2==4) cout << "MAU ";
	else if (rs2==5) cout << "KI ";
	else if (rs2==6) cout <<"CANH ";
	else if (rs2==7) cout << "TAN ";
	else if (rs2==8) cout << "NHAM ";
	else if (rs2==9) cout << "QUY ";
	if (x<2000){
		int sum = rs1%12;
		if (sum==1) cout << "SUU";
		else if (sum==2) cout << "DAN";
		else if (sum==3) cout << "MAO";
		else if (sum==4) cout << "THIN";
		else if (sum==5) cout << "TI";
		else if (sum==6) cout << "NGO";
		else if (sum==7) cout << "MUI";
		else if (sum==8) cout << "THAN";
		else if (sum==9) cout << "DAU";
		else if (sum==10) cout << "TUAT";
		else if (sum==11) cout << "HOI";
		else if (sum==0) cout << "TY";
	}
	else if (x>=2000){
		int sum = (rs1+4)%12;
		if (sum==1) cout << "SUU";
		else if (sum==2) cout << "DAN";
		else if (sum==3) cout << "MAO";
		else if (sum==4) cout << "THIN";
		else if (sum==5) cout << "TI";
		else if (sum==6) cout << "NGO";
		else if (sum==7) cout << "MUI";
		else if (sum==8) cout << "THAN";
		else if (sum==9) cout << "DAU";
		else if (sum==10) cout << "TUAT";
		else if (sum==11) cout << "HOI";
		else if (sum==0) cout << "TY";
	}
	
}
