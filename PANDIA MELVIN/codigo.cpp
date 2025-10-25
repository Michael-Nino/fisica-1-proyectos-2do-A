// simple_solar.cpp
#include <iostream>
#include <cmath>
#include <iomanip>
using namespace std;

const double PI = 3.14159265358979323846;
double deg2rad(double deg) { return deg * PI / 180.0; }

int main() {
    cout << fixed << setprecision(2);
    double latitud, G0;
    cout << "=== Simulacion simple: Inclinacion optima de panel solar ===\n";
    cout << "Ingresa latitud (grados, sur negativo) : ";
    if (!(cin >> latitud)) return 1;
    cout << "Ingresa irradiancia base G0 (W/m^2) ";
    if (!(cin >> G0)) return 1;

    double mejorTilt = 0.0, mejorG = -1.0;
    cout << "\nAngulo(deg)   Irradiancia(W/m^2)\n";
    cout << "---------------------------------\n";
    for (int tilt = 0; tilt <= 30; ++tilt) {
        double incidenciaDeg = fabs(fabs(latitud) - tilt);
        double incidenciaRad = deg2rad(incidenciaDeg);
        double G = G0 * cos(incidenciaRad);
        if (G < 0) G = 0;
        cout << setw(5) << tilt << "°           " << setw(8) << G << "\n";
        if (G > mejorG) { mejorG = G; mejorTilt = tilt; }
    }
    cout << "---------------------------------\n";
    cout << "Inclinacion optima aproximada: " << mejorTilt << " grados\n";
    cout << "Irradiancia maxima aproximada: " << mejorG << " W/m^2\n";
    cout << "---------------------------------\n";
    cout << "\nNota: modelo didactico (mediodia). Para mayor precision usar datos horarios.\n";
    return 0;
}