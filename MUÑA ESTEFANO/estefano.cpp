#include <iostream>
#include <cmath>
using namespace std;

int main() {
    double v0, angulo, g = 9.81;
    cout << "Ingrese la velocidad inicial (m/s): ";
    cin >> v0;
    cout << "Ingrese el ángulo de lanzamiento (grados): ";
    cin >> angulo;

    double rad = angulo * M_PI / 180.0;
    double vx = v0 * cos(rad);
    double vy = v0 * sin(rad);
    double tiempo_vuelo = (2 * vy) / g;
    double alcance = vx * tiempo_vuelo;
    double altura_max = (vy * vy) / (2 * g);

    cout << "\n===== RESULTADOS DE LA SIMULACIÓN =====\n";
    cout << "Tiempo total de vuelo: " << tiempo_vuelo << " s\n";
    cout << "Alcance máximo: " << alcance << " m\n";
    cout << "Altura máxima: " << altura_max << " m\n";
    cout << "\nPosiciones (x, y):\n";

    for (double t = 0; t <= tiempo_vuelo; t += 0.1) {
        double x = vx * t;
        double y = vy * t - 0.5 * g * t * t;
        if (y < 0) y = 0;
        cout << "t=" << t << "s -> (" << x << ", " << y << ")\n";
    }

    return 0;
}