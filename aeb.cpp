#include <iostream>
using namespace std;

// TTC = time to collision = distance / speed
string decide(double distance, double speed) {
    if (speed <= 0) return "SAFE";
    double ttc = distance / speed;
    if (ttc < 1.5) return "BRAKE";
    if (ttc < 3.0) return "WARNING";
    return "SAFE";
}

int main() {
    double tests[][2] = {{50,10}, {20,10}, {10,10}, {100,30}, {5,0}};

    for (auto &t : tests) {
        cout << "distance=" << t[0] << "m speed=" << t[1]
             << "m/s -> " << decide(t[0], t[1]) << endl;
    }
}