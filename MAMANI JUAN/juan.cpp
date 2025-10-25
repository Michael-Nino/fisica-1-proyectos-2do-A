#include <iostream>
#include <iomanip>
#include <vector>
#include <cmath>
#include <algorithm>
#include <numeric>

using namespace std;

struct Resultado {
    int angulo;
    double radiacion_HT;
    double produccion_neta;
    double ganancia_porcentual;
};

void buscar_angulo(int angulo_consulta, const vector<Resultado>& resultados) {
    auto it = find_if(resultados.begin(), resultados.end(), 
        [angulo_consulta](const Resultado& r) {
            return r.angulo == angulo_consulta;
        });

    cout << "\n--- RESULTADO DE LA CONSULTA: " << angulo_consulta << "° ---\n";

    if (it != resultados.end()) {
        cout << fixed << setprecision(2);
        cout << "Radiación Total Anual (H_T): " << it->radiacion_HT << " kWh/m2*año\n";
        cout << "Producción Neta Estimada: " << it->produccion_neta << " kWh/año\n";
        cout << "Ganancia vs. Horizontal: " << it->ganancia_porcentual << "%\n";
    } else {
        cout << "Ángulo no disponible. Solo se simularon valores de 0° a 45° en incrementos de 5°.\n";
    }
    cout << "------------------------------------------\n";
}

int main() {
    const double LATITUD = -15.825;
    const double POTENCIA_KWP = 1.00;
    const double PERDIDAS = 0.15;
    const double EFICIENCIA_NETA = 1.0 - PERDIDAS;

    vector<int> angulos = {0, 5, 10, 15, 20, 25, 30, 35, 40, 45};
    vector<double> radiacion_HT = {
        2347.8, 2423.5, 2454.4, 2464.7, 2456.8, 
        2434.9, 2402.7, 2363.3, 2318.5, 2270.8
    };

    vector<Resultado> resultados;

    for (size_t i = 0; i < angulos.size(); ++i) {
        Resultado r;
        r.angulo = angulos[i];
        r.radiacion_HT = radiacion_HT[i];
        r.produccion_neta = radiacion_HT[i] * EFICIENCIA_NETA * POTENCIA_KWP;
        resultados.push_back(r);
    }

    double produccion_base = resultados[0].produccion_neta;
    for (size_t i = 0; i < resultados.size(); ++i) {
        resultados[i].ganancia_porcentual = (resultados[i].produccion_neta - produccion_base) / produccion_base * 100.0;
    }
    
    auto max_it = max_element(resultados.begin(), resultados.end(), 
        [](const Resultado& a, const Resultado& b) {
            return a.produccion_neta < b.produccion_neta;
        });
    
    int optimo_beta = max_it->angulo;
    double produccion_max = max_it->produccion_neta;
    double ganancia_max = max_it->ganancia_porcentual;

    cout << "============================================================\n";
    cout << "        SIMULADOR DE INCLINACIÓN ÓPTIMA FOTOVOLTAICA        \n";
    cout << "============================================================\n";
    cout << "Ubicación: Puno, Perú (Latitud: " << fixed << setprecision(3) << LATITUD << "°S)\n";
    cout << "Sistema: " << fixed << setprecision(2) << POTENCIA_KWP << " kWp | Pérdidas: " << PERDIDAS * 100.0 << "%\n";
    cout << "------------------------------------------------------------\n";
    
    cout << setw(10) << "Beta (°)" 
         << setw(15) << "H_T (kWh/m2)" 
         << setw(20) << "Prod. Neta (kWh)" 
         << setw(15) << "Ganancia (%)" << endl;
    cout << "------------------------------------------------------------\n";

    for (const auto& r : resultados) {
        cout << setw(10) << r.angulo
             << setw(15) << fixed << setprecision(1) << r.radiacion_HT
             << setw(20) << fixed << setprecision(2) << r.produccion_neta
             << setw(14) << fixed << setprecision(2) << r.ganancia_porcentual << "%";
        
        if (r.angulo == optimo_beta) {
            cout << "  <--- OPTIMO";
        }
        cout << endl;
    }
    cout << "============================================================\n";
    cout << "INCLINACIÓN ÓPTIMA: " << optimo_beta << " grados (" << fixed << setprecision(2) << ganancia_max << "% de ganancia).\n";
    cout << "============================================================\n";

    int angulo_consulta = -1;
    cout << "\nIngrese un ángulo de inclinación (ej: 25) para ver su rendimiento, o 0 para finalizar: ";
    
    cin.clear();
    cin.ignore(numeric_limits<streamsize>::max(), '\n');
    
    while (true) {
        if (!(cin >> angulo_consulta)) {
            cout << "Entrada no válida. Por favor, ingrese un número.\n";
            cin.clear();
            cin.ignore(numeric_limits<streamsize>::max(), '\n');
            continue;
        }

        if (angulo_consulta == 0) {
            cout << "Finalizando la simulación. ¡Gracias!\n";
            break;
        }
        
        buscar_angulo(angulo_consulta, resultados);
        
        cout << "\nIngrese otro ángulo para consultar (o 0 para finalizar): ";
    }
    
    return 0;
}