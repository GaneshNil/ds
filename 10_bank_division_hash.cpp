#include <iostream>
#include <string>
using namespace std;

const int SIZE = 10;
struct Node {
    long long number;
    string name;
    Node* next;
};

Node* table[SIZE] = {NULL};

int hashFunction(long long number) {
    return number % SIZE;
}

void insert(long long number, string name) {
    if (number <= 0) {
        cout << "Invalid account number\n";
        return;
    }
    int index = hashFunction(number);
    Node* temp = table[index];
    while (temp != NULL) {
        if (temp->number == number) {
            cout << "Duplicate account\n";
            return;
        }
        temp = temp->next;
    }
    if (table[index] != NULL)
        cout << "Collision at index " << index << endl;

    Node* newNode = new Node;
    newNode->number = number;
    newNode->name = name;
    newNode->next = table[index];
    table[index] = newNode;
}

void search(long long number) {
    if (number <= 0) {
        cout << "Invalid account number\n";
        return;
    }
    int index = hashFunction(number);
    Node* temp = table[index];
    while (temp != NULL) {
        if (temp->number == number) {
            cout << "Found: " << temp->number << " " << temp->name << endl;
            return;
        }
        temp = temp->next;
    }
    cout << "Account not found\n";
}

void display() {
    for (int i = 0; i < SIZE; i++) {
        cout << i << ": ";
        Node* temp = table[i];
        while (temp != NULL) {
            cout << temp->number << " (" << temp->name << ") -> ";
            temp = temp->next;
        }
        cout << "NULL\n";
    }
}

int main() {
    insert(1001, "Ganesh");
    insert(1011, "Aditya");
    insert(1021, "Riya");
    insert(1002, "Neha");
    display();

    int choice;
    long long number;
    string name;
    while (true) {
        cout << "\n1.Insert 2.Search 3.Display 0.Exit\nChoice: ";
        cin >> choice;
        if (!cin || choice == 0)
            break;
        if (choice == 1) {
            cout << "Account number: ";
            cin >> number;
            if (!cin) break;
            cout << "Name: ";
            cin >> name;
            insert(number, name);
        } else if (choice == 2) {
            cout << "Account number: ";
            cin >> number;
            if (!cin) break;
            search(number);
        } else if (choice == 3) {
            display();
        } else {
            cout << "Invalid choice\n";
        }
    }
    for (int i = 0; i < SIZE; i++) {
        while (table[i] != NULL) {
            Node* temp = table[i];
            table[i] = temp->next;
            delete temp;
        }
    }
    return 0;
}
