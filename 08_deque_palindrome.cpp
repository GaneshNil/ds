#include <iostream>
#include <deque>
#include <string>
using namespace std;

int main() {
    string text;
    deque<char> d;
    cout << "Enter a string: ";
    getline(cin, text);

    for (int i = 0; i < (int)text.length(); i++) {
        char ch = text[i];
        if (ch >= 'A' && ch <= 'Z')
            ch = ch + ('a' - 'A');
        if ((ch >= 'a' && ch <= 'z') || (ch >= '0' && ch <= '9'))
            d.push_back(ch);
    }

    bool palindrome = true;
    while (d.size() > 1) {
        if (d.front() != d.back()) {
            palindrome = false;
            break;
        }
        d.pop_front();
        d.pop_back();
    }

    if (palindrome)
        cout << "Palindrome\n";
    else
        cout << "Not a palindrome\n";
    return 0;
}
