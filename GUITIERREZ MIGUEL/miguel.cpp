//   FISICA 1 ;
// prueba 1
#include <iostream>
#include <cmath>
#include <iomanip>
using namespace std;

int main() {
    int n;
    cout << "Numero de fuerzas: ";
    if (!(cin >> n)) return 0;

    double Rx = 0.0, Ry = 0.0;

    for (int i = 0; i < n; i++) {
        double mag, ang;
        cout << "Fuerza " << i + 1 << " (magnitud angulo_deg): ";
        cin >> mag >> ang;

        double angRad = ang * M_PI / 180.0; // Conversión a radianes
        Rx += mag * cos(angRad);
        Ry += mag * sin(angRad);
    }

    cout << fixed << setprecision(6);
    cout << "Suma Rx = " << Rx << ", Ry = " << Ry << "\n";

    if (abs(Rx) < 1e-6 && abs(Ry) < 1e-6)
        cout << "Sistema en equilibrio\n";
    else
        cout << "No hay equilibrio (resultante distinta de cero)\n";

    return 0;
}
*/



//prueba 2 .
/*
  #include <iostream>
#include <cmath>      /
#include <iomanip>
using namespace std;

int main() {
    double m, g = 9.81, alpha_deg, mu_k;

    cout << "Ingrese la masa del bloque (kg): ";
    cin >> m;
    cout << "Ingrese el angulo del plano (grados): ";
    cin >> alpha_deg;
    cout << "Ingrese el coeficiente de friccion cinetica: ";
    cin >> mu_k;


    double alpha = alpha_deg * M_PI / 180.0;


    double a = g * sin(alpha) - mu_k * g * cos(alpha);

    cout << "\nPlano inclinado: alpha = " << alpha_deg << " grados, mu_k = " << mu_k << endl;
    cout << "Aceleracion a = " << a << " m/s^2\n\n";

    double dt = 0.01;
    double t = 0.0;
    double x = 0.0;
    double v = 0.0;

    cout << "t (s)\t\tx (m)\t\tv (m/s)\n";

    for (int i = 0; i < 1000; i++) {
        cout << fixed << setprecision(3)
             << t << "\t\t" << x << "\t\t" << v << "\n";

        v += a * dt;
        x += v * dt;
        t += dt;
    }

    return 0;
}



/*

#include <iostream>
#include <cmath>
#include <iomanip>
using namespace std;

struct State {
    double x;
    double vx;
    double y;
    double vy;
};

struct Params {
    double g = 9.81;
    double k = 0.00576;
};


State deriv(const State &s, const Params &p) {
    State ds;
    double v = sqrt(s.vx * s.vx + s.vy * s.vy);
    double ax = 0.0, ay = -p.g;


    if (v > 1e-12) {
        ax += -p.k * v * s.vx;
        ay += -p.k * v * s.vy;
    }

    ds.x = s.vx;
    ds.vx = ax;
    ds.y = s.vy;
    ds.vy = ay;

    return ds;
}


State add(const State &a, const State &b, double factor) {
    State r;
    r.x = a.x + factor * b.x;
    r.vx = a.vx + factor * b.vx;
    r.y = a.y + factor * b.y;
    r.vy = a.vy + factor * b.vy;
    return r;
}

int main() {

    double v0, theta_deg;

    cout << "Ingrese la velocidad inicial (m/s): ";
    cin >> v0;
    cout << "Ingrese el angulo de lanzamiento (grados): ";
    cin >> theta_deg;

    double theta = theta_deg * M_PI / 180.0;
    double vx0 = v0 * cos(theta);
    double vy0 = v0 * sin(theta);

    Params p;
    p.k = 0.00576;


    double dt = 0.01;
    double t = 0.0;
    State s{0.0, vx0, 0.0, vy0};

    cout << "t (s), x (m), y (m), vx (m/s), vy (m/s)\n";
    cout << fixed << setprecision(4);

    while (s.y >= 0.0 || t == 0.0) {
        cout << t << ", " << s.x << ", " << s.y << ", " << s.vx << ", " << s.vy << "\n";


        State k1 = deriv(s, p);
        State k2 = deriv(add(s, k1, dt / 2.0), p);
        State k3 = deriv(add(s, k2, dt / 2.0), p);
        State k4 = deriv(add(s, k3, dt), p);


        s.x += dt * (k1.x + 2 * k2.x + 2 * k3.x + k4.x) / 6.0;
        s.vx += dt * (k1.vx + 2 * k2.vx + 2 * k3.vx + k4.vx) / 6.0;
        s.y += dt * (k1.y + 2 * k2.y + 2 * k3.y + k4.y) / 6.0;
        s.vy += dt * (k1.vy + 2 * k2.vy + 2 * k3.vy + k4.vy) / 6.0;

        t += dt;
        if (t > 100.0) break;
    }

    return 0;
}
*/