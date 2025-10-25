#include <iostream>
#include <cmath>
#include <iomanip>

using namespace std;

const double PI = 3.14159265358979323846;
const double LATITUD_PUNO = -15.84;

double toRadians(double degrees) {
    return degrees * PI / 180.0;
}

double calcularEficiencia(int dia, double anguloPanel) {
    // Calcular declinación solar para el día específico
    double declinacion = 23.45 * sin(toRadians(360.0/365.0 * (dia - 81)));
    
    // Calcular eficiencia del panel
    double eficiencia = sin(toRadians(declinacion)) * sin(toRadians(LATITUD_PUNO - anguloPanel)) 
                      + cos(toRadians(declinacion)) * cos(toRadians(LATITUD_PUNO - anguloPanel));
    
    return max(0.0, eficiencia); // No valores negativos
}

string obtenerEstacion(int dia) {
    if (dia >= 336 || dia <= 60) return "Verano";
    else if (dia >= 151 && dia <= 240) return "Invierno";
    else return "Equinoccio";
}

string obtenerMes(int dia) {
    string meses[] = {"Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
                     "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"};
    int mes = (dia - 1) / 30;
    return meses[mes % 12];
}

int main() {
    int dia;
    double angulo;
    
    cout << "==================================" << endl;
    cout << "  SIMULADOR INTERACTIVO - PUNO" << endl;
    cout << "==================================" << endl;
    
    while (true) {
        cout << "\nIngrese el dia del año (1-365, 0 para salir): ";
        cin >> dia;
        
        if (dia == 0) {
            cout << "¡Hasta luego!" << endl;
            break;
        }
        
        if (dia < 1 || dia > 365) {
            cout << "Día inválido. Debe ser entre 1 y 365." << endl;
            continue;
        }
        
        cout << "Ingrese el angulo del panel (0-90°): ";
        cin >> angulo;
        
        if (angulo < 0 || angulo > 90) {
            cout << "Ángulo inválido. Debe ser entre 0 y 90°." << endl;
            continue;
        }
        
        // Calcular resultados
        double eficiencia = calcularEficiencia(dia, angulo);
        string estacion = obtenerEstacion(dia);
        string mes = obtenerMes(dia);
        
        // Mostrar resultados
        cout << "\n📊 RESULTADOS PARA EL DIA " << dia << ":" << endl;
        cout << "==================================" << endl;
        cout << "Mes: " << mes << endl;
        cout << "Estacion: " << estacion << endl;
        cout << "Angulo del panel: " << angulo << "°" << endl;
        cout << "Eficiencia: " << fixed << setprecision(3) << eficiencia << endl;
        cout << "Eficiencia (%): " << setprecision(1) << (eficiencia * 100) << "%" << endl;
        
        // Comparar con ángulo óptimo del día
        double mejorEficiencia = 0.0;
        double mejorAnguloDia = 0.0;
        
        for (int testAngulo = 0; testAngulo <= 90; testAngulo += 5) {
            double eff = calcularEficiencia(dia, testAngulo);
            if (eff > mejorEficiencia) {
                mejorEficiencia = eff;
                mejorAnguloDia = testAngulo;
            }
        }
        
        cout << "\n💡 COMPARACION:" << endl;
        cout << "Angulo optimo para este dia: " << mejorAnguloDia << "°" << endl;
        cout << "Eficiencia optima: " << setprecision(3) << mejorEficiencia << endl;
        
        if (angulo != mejorAnguloDia) {
            double diferencia = ((mejorEficiencia - eficiencia) / mejorEficiencia) * 100;
            cout << "Tu angulo es " << setprecision(1) << diferencia << "% menos eficiente" << endl;
        } else {
            cout << "✅ ¡Tu angulo es el optimo para este dia!" << endl;
        }
        
        // Mostrar algunos ángulos de referencia
        cout << "\n🎯 ANGULOS DE REFERENCIA:" << endl;
        cout << "0° (verano): " << setprecision(3) << calcularEficiencia(dia, 0) << endl;
        cout << "16° (anual): " << calcularEficiencia(dia, 16) << endl;
        cout << "30° (invierno): " << calcularEficiencia(dia, 30) << endl;
    }
    
    return 0;
}