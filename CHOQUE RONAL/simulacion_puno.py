import numpy as np
import matplotlib.pyplot as plt

# --- Parámetros de entrada ---
lat = -15.84          # Latitud de Puno (grados)
rho = 0.25            # Albedo

# Datos mensuales de irradiación solar en Puno (kWh/m²/día) - Fuente: PVGIS
GHI = np.array([6.48, 6.23, 6.22, 5.98, 5.79, 5.42, 5.65, 6.05, 6.35, 6.58, 6.62, 6.45])
DNI = np.array([5.35, 5.10, 5.15, 5.00, 4.85, 4.50, 4.70, 5.05, 5.30, 5.50, 5.55, 5.40])
DIF = np.array([1.13, 1.13, 1.07, 0.98, 0.94, 0.92, 0.95, 1.00, 1.05, 1.08, 1.07, 1.05])

# Día promedio de cada mes (para cálculo de declinación solar)
dias_promedio = np.array([17, 47, 75, 105, 135, 162, 198, 228, 258, 288, 318, 344])

# Días por mes (año no bisiesto)
dias_mes = np.array([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31])

# Convertir latitud a radianes
phi = np.radians(lat)

# Rango de inclinación a evaluar
betas = np.arange(0, 46, 1)  # 0° a 45°
irradiacion_anual = []

# --- Simulación principal ---
for beta_deg in betas:
    beta = np.radians(beta_deg)
    G_T_anual = 0.0
    
    for i in range(12):
        n = dias_promedio[i]
        # Declinación solar (en grados, luego a radianes)
        delta_deg = 23.45 * np.sin(np.radians((360.0 / 365.0) * (284 + n)))
        delta = np.radians(delta_deg)
        
        # Ángulo cenital al mediodía
        cos_theta_z = np.sin(phi) * np.sin(delta) + np.cos(phi) * np.cos(delta)
        cos_theta_z = np.clip(cos_theta_z, -1.0, 1.0)
        
        # Ángulo de incidencia (acimut = 0° → norte)
        cos_theta = (
            np.sin(delta) * np.sin(phi) * np.cos(beta)
            - np.sin(delta) * np.cos(phi) * np.sin(beta)
            + np.cos(delta) * np.cos(phi) * np.cos(beta)
            + np.cos(delta) * np.sin(phi) * np.sin(beta)
        )
        cos_theta = np.clip(cos_theta, -1.0, 1.0)
        
        # Componente directa sobre plano horizontal
        G_b = DNI[i] * max(0, cos_theta_z)
        
        # Factores de conversión
        if cos_theta_z > 0 and cos_theta > 0:
            R_b = cos_theta / cos_theta_z
        else:
            R_b = 0.0
        
        R_d = (1 + np.cos(beta)) / 2.0
        R_rho = (1 - np.cos(beta)) / 2.0
        
        # Irradiación diaria sobre panel inclinado
        G_T_dia = G_b * R_b + DIF[i] * R_d + GHI[i] * rho * R_rho
        
        # Acumular energía mensual
        G_T_anual += G_T_dia * dias_mes[i]
    
    irradiacion_anual.append(G_T_anual)

# Convertir a array y encontrar el óptimo
irradiacion_anual = np.array(irradiacion_anual)
indice_opt = np.argmax(irradiacion_anual)
beta_opt = betas[indice_opt]
G_max = irradiacion_anual[indice_opt]

# --- Mostrar resultados ---
print("RESULTADOS DE LA SIMULACIÓN")
print(f"Ángulo de inclinación óptimo: {beta_opt}°")
print(f"Irradiación anual máxima: {G_max:.1f} kWh/m²/año")

# Comparaciones
G_latitud = irradiacion_anual[np.argmin(np.abs(betas - 15.84))]
G_horizontal = irradiacion_anual[0]
print(f"Irradiación a 0° (horizontal): {G_horizontal:.1f} kWh/m²/año")
print(f"Irradiación a 15.84° (latitud): {G_latitud:.1f} kWh/m²/año")

# --- Gráfico ---
plt.figure(figsize=(10, 6))
plt.plot(betas, irradiacion_anual, 'b-', linewidth=2, label='Irradiación anual')
plt.axvline(beta_opt, color='r', linestyle='--', label=f'Óptimo: {beta_opt}°')
plt.title('Irradiación anual vs. Ángulo de inclinación\n(Puno, Perú)', fontsize=14)
plt.xlabel('Ángulo de inclinación β (grados)', fontsize=12)
plt.ylabel('Irradiación anual (kWh/m²/año)', fontsize=12)
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()