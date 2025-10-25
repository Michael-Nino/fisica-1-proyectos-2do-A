#include <iostream>
#include <iomanip>
#include <vector>
#include <cmath>
#include <algorithm>
#include <string> // Necesaria para manejar la ubicación como string

using namespace std;

int main() {
    // --- 1. PARÁMETROS FIJOS DEL SISTEMA Y UBICACIÓN ---
    // ¡REEMPLAZA ESTOS VALORES CON TUS PROPIOS DATOS!

    const string UBICACION = "TU_CIUDAD, TU_PAÍS"; // Ejemplo: "Juliaca, Perú"
    const double LATITUD = 0.00; // Ejemplo: -15.483 para Juliaca
    const double POTENCIA_KWP = 1.00;
    const double PERDIDAS = 0.14; // Ejemplo: 14% de pérdidas (L)
    const double EFICIENCIA_NETA = 1.0 - PERDIDAS; // Se calcula automáticamente

    // --- 2. DATOS DE ENTRADA (H_T obtenidos de PVGIS o similar) ---
    // ¡ASEGÚRATE DE QUE LOS VECTORES 'angulos' Y 'radiacion_HT' TENGAN EL MISMO NÚMERO DE ELEMENTOS!
    
    // Lista de ángulos de inclinación (Beta) a probar
    vector<int> angulos = {0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50}; 
    
    // Radiación Total Anual (H_T) en kWh/m2, CORRESPONDIENTE a cada ángulo
    vector<double> radiacion_HT = {
        2400.0, 2480.5, 2510.4, 2520.7, 2515.8,  
        2490.9, 2450.7, 2400.3, 2340.5, 2270.8, 2190.0
    };

    // --- 3. VECTORES PARA ALMACENAR LOS RESULTADOS CALCULADOS ---
    vector<double> produccion_neta;
    vector<double> ganancia_porcentual;

    // VALIDACIÓN DE DATOS (Opcional, pero recomendado)
    if (angulos.size() != radiacion_HT.size()) {
        cerr << "ERROR: El número de ángulos y el número de datos de radiación no coinciden." << endl;
        cerr << "Asegúrese de que ambos vectores tengan la misma cantidad de elementos." << endl;
        return 1; // Salida con error
    }

    // --- 4. CÁLCULO DE PRODUCCIÓN (E_neta = H_T * Eficiencia * P_kWp) ---
    for (size_t i = 0; i < angulos.size(); ++i) {
        double E_neta = radiacion_HT[i] * EFICIENCIA_NETA * POTENCIA_KWP;
        produccion_neta.push_back(E_neta);
    }

    // --- 5. CÁLCULO DE GANANCIA PORCENTUAL (Referencia: 0 grados) ---
    // Si no se encuentra un ángulo de 0 grados, usa el primer elemento como base.
    double produccion_base = produccion_neta[0]; 
    for (size_t i = 0; i < angulos.size(); ++i) {
        double ganancia_pct = (produccion_neta[i] - produccion_base) / produccion_base * 100.0;
        ganancia_porcentual.push_back(ganancia_pct);
    }
    
    // --- 6. IDENTIFICAR EL ÁNGULO ÓPTIMO ---
    auto max_it = max_element(produccion_neta.begin(), produccion_neta.end());
    size_t indice_optimo = distance(produccion_neta.begin(), max_it);
    
    int optimo_beta = angulos[indice_optimo];
    double produccion_max = *max_it;
    double ganancia_max = ganancia_porcentual[indice_optimo];

    // --- 7. INTERACCIÓN Y SALIDA DE RESULTADOS ---
    cout << "============================================================\n";
    cout << "          SIMULADOR DE INCLINACIÓN ÓPTIMA FOTOVOLTAICA      \n";
    cout << "============================================================\n";
    cout << "Ubicación: " << UBICACION << " (Latitud: " << fixed << setprecision(3) << LATITUD << "°)\n";
    cout << "Sistema: " << fixed << setprecision(2) << POTENCIA_KWP << " kWp | Pérdidas: " << PERDIDAS * 100.0 << "%\n";
    cout << "------------------------------------------------------------\n";
    
    // Encabezados de la tabla
    cout << setw(10) << "Beta (°)"  
         << setw(15) << "H_T (kWh/m2)"  
         << setw(20) << "Prod. Neta (kWh)"  
         << setw(15) << "Ganancia (%)" << endl;
    cout << "------------------------------------------------------------\n";

    // Impresión de resultados por ángulo
    for (size_t i = 0; i < angulos.size(); ++i) {
        cout << setw(10) << angulos[i]
             << setw(15) << fixed << setprecision(1) << radiacion_HT[i]
             << setw(20) << fixed << setprecision(2) << produccion_neta[i]
             << setw(14) << fixed << setprecision(2) << ganancia_porcentual[i] << "%";
        
        if (i == indice_optimo) {
            cout << "  <--- OPTIMO";
        }
        cout << endl;
    }
    cout << "============================================================\n";
    cout << "CONCLUSIÓN DE LA SIMULACIÓN:\n";
    cout << "La INCLINACIÓN ÓPTIMA ANUAL es: " << optimo_beta << " grados.\n";
    cout << "Producción Máxima Obtenida: " << fixed << setprecision(2) << produccion_max << " kWh/año.\n";
    cout << "Ganancia Total vs. 0°: " << fixed << setprecision(2) << ganancia_max << "%.\n";
    cout << "============================================================\n";

    // Interacción para que el usuario pueda ver los resultados antes de cerrar
    cout << "\nPresione ENTER para finalizar la simulación...\n";
    cin.ignore(); 
    cin.get();     
    
    return 0;
}