#include <iostream>
#include <string>
using namespace std;

const int SIZE = 31;
struct Employee {
    int id;
    string name;
    string department;
};
Employee table[SIZE];
int records = 0;
int collisions = 0;

void insert(int id, string name, string dept) {
    int index = id % SIZE;
    int steps = 0;
    while (table[index].id != -1 && steps < SIZE) {
        if (table[index].id == id) {
            cout << "Duplicate ID\n";
            return;
        }
        collisions++;
        cout << "Collision at index " << index << endl;
        index = (index + 1) % SIZE;
        steps++;
    }
    if (steps == SIZE) {
        cout << "Table full\n";
        return;
    }
    table[index].id = id;
    table[index].name = name;
    table[index].department = dept;
    records++;
}

int main() {
    for (int i = 0; i < SIZE; i++)
        table[i].id = -1;

    // All IDs have the same initial hash, forming a cluster.
    string names[22] = {"Aarav", "Aditya", "Ananya", "Atharva", "Ganesh",
        "Isha", "Kabir", "Meera", "Neha", "Omkar", "Pranav", "Riya",
        "Shreyas", "Vedant", "Yash", "Amol", "Kiran", "Pooja", "Rohan",
        "Sneha", "Varun", "Vivek"};
    string departments[3] = {"Computer", "Admin", "Accounts"};
    for (int i = 0; i < 22; i++)
        insert(100 + i * SIZE, names[i], departments[i % 3]);

    int cluster = 0;
    int longest = 0;
    for (int i = 0; i < SIZE; i++) {
        cout << i << ": ";
        if (table[i].id == -1) {
            cout << "Empty\n";
            cluster = 0;
        } else {
            cout << table[i].id << " " << table[i].name
                 << " " << table[i].department << endl;
            cluster++;
            if (cluster > longest)
                longest = cluster;
        }
    }
    cout << "Collisions: " << collisions << endl;
    cout << "Load factor: " << (float)records / SIZE << endl;
    cout << "Longest cluster: " << longest << endl;
    return 0;
}
