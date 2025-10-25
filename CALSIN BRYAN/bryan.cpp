#include <iostream>
#include <vector>
#include <iomanip>
using namespace std;

double factor_por_inclinacion(int beta) {
    switch(beta) {
        case 0: return 0.897;
        case 15: return 1.000;
        case 25: return 0.980;
        case 35: return 0.950;
        case 45: return 0.910;
        default: return 0.90 + 0.0015 * beta;
    }
}

int main() {
    double HGH_kwh_m2_d = 5.5;
    double HGH_año = HGH_kwh_m2_d * 365.0;
    double area = 1.0;
    double eficiencia = 0.20;
    double perdidas = 0.15;

    cout << fixed << setprecision(1);
    cout << "-----------------------------------------------\n";
    cout << "  CALCULO DE ENERGIA SOLAR EN PUNO (PERU)\n";
    cout << "-----------------------------------------------\n\n";
    cout << "Datos usados:\n";
    cout << "  Radiacion Global Horizontal = " << HGH_kwh_m2_d << " kWh/m2/dia\n";
    cout << "  Eficiencia del panel = " << eficiencia * 100 << "%\n";
    cout << "  Perdidas del sistema = " << perdidas * 100 << "%\n\n";

    cout << "Inclinacion | H_radiacion (kWh/m2/año) | Energia (kWh/año)\n";
    cout << "------------------------------------------------------------\n";

    vector<int> angulos = {0, 15, 25, 35, 45};
    for (int beta : angulos) {
        double f = factor_por_inclinacion(beta);
        double H_radiacion = HGH_año * f;
        double Energia = area * eficiencia * H_radiacion * (1.0 - perdidas);
        cout << setw(10) << beta << "° | "
             << setw(21) << H_radiacion << " | "
             << setw(14) << Energia;
        if (beta == 15) cout << "  <-- Mayor rendimiento en Puno";
        cout << "\n";
    }

    cout << "\nIngrese un angulo de inclinacion para medir en Puno: ";
    int ang;
    if (!(cin >> ang)) return 0;

    double f_custom = factor_por_inclinacion(ang);
    double H_radiacion_custom = HGH_año * f_custom;
    double Energia_custom = area * eficiencia * H_radiacion_custom * (1.0 - perdidas);

    cout << "\n------------------------------------------------------------\n";
    cout << "RESULTADO PARA PUNO:\n";
    cout << "Angulo ingresado = " << ang << "°\n";
    cout << "H_radiacion = " << H_radiacion_custom << " kWh/m2/año\n";
    cout << "Energia generada = " << Energia_custom << " kWh/año\n";
    if (ang == 15) cout << "Este es el angulo mas eficiente en Puno.\n";
    cout << "------------------------------------------------------------\n";

    return 0;
}