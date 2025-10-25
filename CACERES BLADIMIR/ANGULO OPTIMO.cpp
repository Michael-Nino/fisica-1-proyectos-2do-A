#include <iostream>
#include <vector>
#include <iomanip>
#include <algorithm>
using namespace std;

const double RADIACION_DIARIA_PUNO = 5.5;
const double SUPERFICIE_PANEL = 1.0;
const double EFICIENCIA = 0.20;
const double PERDIDAS = 0.15;
const int ANGULO_OPTIMO_MIN = 15;
const int ANGULO_OPTIMO_MAX = 16;

double obtenerFactorSolarReal(int grados) {
    const vector<pair<int, double>> factoresReales = {
        {0, 0.872}, {10, 0.934}, {15, 0.968}, {16, 0.971}, 
        {20, 0.961}, {25, 0.943}, {30, 0.918}, {35, 0.886}, {45, 0.821}
    };
    
    for(const auto& factor : factoresReales) {
        if(factor.first == grados) {
            return factor.second;
        }
    }
    
    for(size_t i = 0; i < factoresReales.size() - 1; i++) {
        if(grados > factoresReales[i].first && grados < factoresReales[i+1].first) {
            double pendiente = (factoresReales[i+1].second - factoresReales[i].second) / 
                             (factoresReales[i+1].first - factoresReales[i].first);
            return factoresReales[i].second + pendiente * (grados - factoresReales[i].first);
        }
    }
    
    return 0.85;
}

void mostrarTablaRealPuno(double radDia, double area, double efic, double perd) {
    double radAnual = radDia * 365;
    vector<int> angulos = {0, 10, 15, 16, 20, 25, 30, 35, 45};
    
    cout << "┌────────────┬────────────────┬──────────────┬──────────────┐\n";
    cout << "│ Inclinación│ Factor Solar   │ Radiación    │ Energía      │\n";
    cout << "│   (grados) │                │ Anual(kWh/m²)│ (kWh/año)    │\n";
    cout << "├────────────┼────────────────┼──────────────┼──────────────┤\n";
    
    for(int angulo : angulos) {
        double factor = obtenerFactorSolarReal(angulo);
        double radiacion = radAnual * factor;
        double energia = area * efic * radiacion * (1 - perd);
        
        string marcaOptimo = (angulo >= ANGULO_OPTIMO_MIN && angulo <= ANGULO_OPTIMO_MAX) ? " ÓPTIMO" : "";
        
        cout << "│" << setw(7) << angulo << "°" << setw(4) << " │"
             << setw(12) << fixed << setprecision(3) << factor << "     │"
             << setw(10) << setprecision(1) << radiacion << "     │"
             << setw(10) << setprecision(1) << energia << "     " << marcaOptimo << "│\n";
    }
    cout << "└────────────┴────────────────┴──────────────┴──────────────┘\n";
}

void simulacionAnguloOptimo(double radDia, double area, double efic, double perd) {
    double factor15 = obtenerFactorSolarReal(15);
    double factor16 = obtenerFactorSolarReal(16);
    
    double energia15 = area * efic * (radDia * 365 * factor15) * (1 - perd);
    double energia16 = area * efic * (radDia * 365 * factor16) * (1 - perd);
    
    cout << fixed << setprecision(3);
    cout << "Angulo 15°:\n";
    cout << "Factor solar: " << factor15 << "\n";
    cout << "Produccion anual: " << setprecision(1) << energia15 << " kWh\n\n";
    
    cout << "Angulo 16°:\n";
    cout << "Factor solar: " << setprecision(3) << factor16 << "\n";
    cout << "Produccion anual: " << setprecision(1) << energia16 << " kWh\n\n";
    
    cout << "Diferencia: " << setprecision(1) << (energia16 - energia15) << " kWh/año\n";
}

int main() {
    cout << "\n";
    cout << "SIMULADOR ENERGIA SOLAR - PUNO\n";
    cout << "ANGULO OPTIMO 15°-16°\n";
    cout << "\n";
    
    cout << "PARAMETROS DE SIMULACION - PUNO:\n";
    cout << "Radiacion diaria promedio: " << RADIACION_DIARIA_PUNO << " kWh/m²\n";
    cout << "Superficie del panel: " << SUPERFICIE_PANEL << " m²\n";
    cout << "Eficiencia del panel: " << EFICIENCIA * 100 << "%\n";
    cout << "Perdidas del sistema: " << PERDIDAS * 100 << "%\n\n";
    
    mostrarTablaRealPuno(RADIACION_DIARIA_PUNO, SUPERFICIE_PANEL, EFICIENCIA, PERDIDAS);
    
    simulacionAnguloOptimo(RADIACION_DIARIA_PUNO, SUPERFICIE_PANEL, EFICIENCIA, PERDIDAS);
    
    cout << "RECOMENDACION PARA PUNO:\n";
    cout << "Configure sus paneles solares entre 15° y 16° de inclinacion\n\n";
    
    cout << "SIMULACION PERSONALIZADA:\n";
    cout << "Ingrese angulo a evaluar (0-90°): ";
    int anguloUsuario;
    cin >> anguloUsuario;
    
    anguloUsuario = max(0, min(90, anguloUsuario));
    
    double factorUsuario = obtenerFactorSolarReal(anguloUsuario);
    double radAnualUsuario = RADIACION_DIARIA_PUNO * 365 * factorUsuario;
    double energiaUsuario = SUPERFICIE_PANEL * EFICIENCIA * radAnualUsuario * (1 - PERDIDAS);
    
    double factorOptimo = obtenerFactorSolarReal(ANGULO_OPTIMO_MAX);
    double energiaOptima = SUPERFICIE_PANEL * EFICIENCIA * RADIACION_DIARIA_PUNO * 365 * factorOptimo * (1 - PERDIDAS);
    double diferencia = energiaOptima - energiaUsuario;
    
    cout << "RESULTADO PARA " << anguloUsuario << "°:\n";
    cout << "Factor solar: " << fixed << setprecision(3) << factorUsuario << "\n";
    cout << "Produccion anual: " << setprecision(1) << energiaUsuario << " kWh\n";
    
    if(anguloUsuario < ANGULO_OPTIMO_MIN || anguloUsuario > ANGULO_OPTIMO_MAX) {
        cout << "Perdida potencial: " << setprecision(1) << diferencia << " kWh/año\n";
        cout << "Recomendacion: Ajuste a " << ANGULO_OPTIMO_MIN << "°-" << ANGULO_OPTIMO_MAX << "°\n";
    } else {
        cout << "Angulo OPTIMO - Produccion maxima\n";
    }
    
    return 0;
}