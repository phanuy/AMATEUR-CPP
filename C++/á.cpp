#include <iostream>
#include <string>
#include <vector>

using namespace std;

vector<string> can_list = {"Canh", "Tân", "Nhâm", "Quý", "Giáp", "?t", "Bính", "Ðinh", "M?u", "K?"};
vector<string> chi_list = {"Tý", "S?u", "D?n", "Mão", "Thìn", "T?", "Ng?", "Mùi", "Thân", "D?u", "Tu?t", "H?i"};

string get_am_lich_name(int year) {
    int can_index = (year - 1980) % 10;
    int chi_index = (year - 1980) % 12;
    
    string can = can_list[can_index];
    string chi = chi_list[chi_index];
    
    return can + " " + chi;
}

int main() {
    int year;
    cout << "Nh?p nam X: ";
    cin >> year;
    
    if (year < 1980 || year > 2100) {
        cout << "Nam X không n?m trong kho?ng 1980 - 2100." << endl;
        return 1;
    }
    
    cout << "Tên âm l?ch c?a nam " << year << " là: " << get_am_lich_name(year) << endl;
    return 0;
}
