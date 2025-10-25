"""
SIMULACIÓN DEL IMPACTO DE LA INCLINACIÓN ÓPTIMA DE UN PANEL SOLAR
Región Puno (2015–2025)
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
import matplotlib.patches as mpatches

# =============================================================================
# DATOS BASE
# =============================================================================

# Datos de radiación solar
RADIACION_HORIZONTAL = 5.99  # kWh/m²·día
ENERGIA_ANUAL_HORIZONTAL = 2186.7  # kWh/m²·año
LATITUD_PUNO = -15.84  # Grados
LATITUD_ABS = abs(LATITUD_PUNO)  # 15.84°

# Inclinaciones a evaluar
INCLINACIONES = np.array([0, 5, 10, 15, 20, 25, 30, 35, 40, 45])

# Datos anuales NASA POWER (2015-2025)
AÑOS = np.array([2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025])
RADIACION_NASA = np.array([5.95, 6.02, 5.98, 6.01, 5.97, 6.00, 5.99, 6.03, 5.96, 5.98, 6.00])

# =============================================================================
# FÓRMULAS FÍSICAS
# =============================================================================

def calcular_radiacion_inclinada(radiacion_horizontal, angulo_panel, latitud):
    """
    Calcula la radiación efectiva sobre un panel inclinado
    Fórmula: I_panel = I_horizontal × cos(θ - φ)
    """
    theta = np.radians(angulo_panel)
    phi = np.radians(latitud)
    factor = max(0, np.cos(theta - phi))
    return radiacion_horizontal * factor

def calcular_todas_inclinaciones(radiacion_base, inclinaciones, latitud):
    radiaciones = [calcular_radiacion_inclinada(radiacion_base, angulo, latitud) for angulo in inclinaciones]
    return np.array(radiaciones)

# =============================================================================
# CÁLCULOS PRINCIPALES
# =============================================================================

print("=" * 70)
print("SIMULACIÓN DE INCLINACIÓN ÓPTIMA - REGIÓN PUNO")
print("=" * 70)
print(f"\nUbicación: Puno, Perú (Latitud: {LATITUD_PUNO}°)")
print(f"Período de análisis: 2015-2025")
print(f"Radiación horizontal promedio: {RADIACION_HORIZONTAL} kWh/m²·día")
print(f"Energía anual horizontal: {ENERGIA_ANUAL_HORIZONTAL} kWh/m²·año")
print("\nCalculando radiación para diferentes inclinaciones...")

radiaciones_calculadas = calcular_todas_inclinaciones(RADIACION_HORIZONTAL, INCLINACIONES, LATITUD_ABS)

idx_optimo = np.argmax(radiaciones_calculadas)
ANGULO_OPTIMO = INCLINACIONES[idx_optimo]
RADIACION_MAXIMA = radiaciones_calculadas[idx_optimo]
ENERGIA_ANUAL_OPTIMA = RADIACION_MAXIMA * 365

MEJORA_ABSOLUTA = RADIACION_MAXIMA - RADIACION_HORIZONTAL
MEJORA_PORCENTUAL = (MEJORA_ABSOLUTA / RADIACION_HORIZONTAL) * 100
MEJORA_ENERGIA_ANUAL = ENERGIA_ANUAL_OPTIMA - ENERGIA_ANUAL_HORIZONTAL

radiacion_panel_optimo_anual = np.array([
    calcular_radiacion_inclinada(rad, ANGULO_OPTIMO, LATITUD_ABS) 
    for rad in RADIACION_NASA
])

angulos_suaves = np.linspace(0, 45, 200)
radiaciones_suaves = calcular_todas_inclinaciones(RADIACION_HORIZONTAL, angulos_suaves, LATITUD_ABS)
eficiencia_relativa = (radiaciones_suaves / RADIACION_MAXIMA) * 100

print(f"\nCálculos completados!")
print(f"Ángulo óptimo encontrado: {ANGULO_OPTIMO}°")
print(f"Radiación máxima: {RADIACION_MAXIMA:.4f} kWh/m²·día")

# =============================================================================
# CREAR VISUALIZACIÓN
# =============================================================================

plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.size'] = 10
plt.rcParams['axes.titlesize'] = 12
plt.rcParams['axes.labelsize'] = 11

fig = plt.figure(figsize=(18, 12), facecolor='white')
gs = GridSpec(3, 3, figure=fig, hspace=0.35, wspace=0.35, height_ratios=[1.2, 1, 0.5])
fig.suptitle('SIMULACIÓN DEL IMPACTO DE LA INCLINACIÓN ÓPTIMA DE UN PANEL SOLAR EN LA REGIÓN PUNO (2015–2025)',
             fontsize=18, fontweight='bold', y=0.98)

# GRÁFICO 1
ax1 = fig.add_subplot(gs[0, :2])
ax1.plot(angulos_suaves, radiaciones_suaves, color='#FF8C00', linewidth=3.5, label='Radiación efectiva')
ax1.scatter(INCLINACIONES, radiaciones_calculadas, color='#FF4500', s=120, edgecolors='white', linewidth=2, label='Puntos evaluados')
ax1.axhline(y=RADIACION_HORIZONTAL, color='#1E90FF', linestyle='--', linewidth=2.5, alpha=0.7, label='Radiación horizontal')
ax1.plot(ANGULO_OPTIMO, RADIACION_MAXIMA, 'r*', markersize=25, markeredgecolor='yellow', markeredgewidth=2, label='Ángulo óptimo')
ax1.axvline(x=ANGULO_OPTIMO, color='red', linestyle=':', linewidth=2, alpha=0.5)
ax1.axvspan(ANGULO_OPTIMO-3, ANGULO_OPTIMO+3, alpha=0.2, color='green')
ax1.set_xlabel('Ángulo de Inclinación θ (°)', fontweight='bold', fontsize=12)
ax1.set_ylabel('Radiación Solar I (kWh/m²·día)', fontweight='bold', fontsize=12)
ax1.set_title('RADIACIÓN EFECTIVA VS ÁNGULO DE INCLINACIÓN', fontsize=14, fontweight='bold', pad=15)
ax1.legend(loc='lower right', fontsize=10, framealpha=0.95)
ax1.grid(True, alpha=0.3, linestyle='--')
ax1.set_xlim(-2, 47)
ax1.set_ylim(5.93, 6.01)

# GRÁFICO 2
ax2 = fig.add_subplot(gs[0, 2])
ax2.plot(angulos_suaves, eficiencia_relativa, color='#32CD32', linewidth=3, label='Eficiencia relativa')
ax2.axhline(y=100, color='red', linestyle='--', linewidth=2, alpha=0.5, label='Eficiencia máxima')
ax2.plot(ANGULO_OPTIMO, 100, 'r*', markersize=20, markeredgecolor='yellow', markeredgewidth=2)
ax2.axhspan(99, 101, alpha=0.2, color='green')
ax2.text(35, 99.3, 'Alta eficiencia (>99%)', fontsize=9, ha='center', style='italic')
ax2.set_xlabel('Ángulo (°)', fontweight='bold')
ax2.set_ylabel('Eficiencia Relativa (%)', fontweight='bold')
ax2.set_title('SENSIBILIDAD DEL RENDIMIENTO', fontsize=12, fontweight='bold', pad=10)
ax2.legend(loc='lower left', fontsize=9)
ax2.grid(True, alpha=0.3)
ax2.set_xlim(0, 45)
ax2.set_ylim(98.5, 100.5)

# GRÁFICO 3
ax3 = fig.add_subplot(gs[1, :])
x = np.arange(len(AÑOS))
width = 0.35
bars1 = ax3.bar(x - width/2, RADIACION_NASA, width, label='Radiación horizontal (NASA)', color='#1E90FF', alpha=0.8, edgecolor='black', linewidth=1.5)
bars2 = ax3.bar(x + width/2, radiacion_panel_optimo_anual, width, label=f'Panel óptimo ({ANGULO_OPTIMO}°)', color='#32CD32', alpha=0.8, edgecolor='black', linewidth=1.5)
for i, (v1, v2) in enumerate(zip(RADIACION_NASA, radiacion_panel_optimo_anual)):
    ax3.text(i - width/2, v1 + 0.01, f'{v1:.2f}', ha='center', va='bottom', fontsize=8, fontweight='bold')
    ax3.text(i + width/2, v2 + 0.01, f'{v2:.2f}', ha='center', va='bottom', fontsize=8, fontweight='bold')
ax3.plot(x, RADIACION_NASA, 'b--o', linewidth=1.5, alpha=0.5)
ax3.plot(x, radiacion_panel_optimo_anual, 'g--o', linewidth=1.5, alpha=0.5)
ax3.set_xlabel('Año', fontweight='bold', fontsize=12)
ax3.set_ylabel('Radiación Solar (kWh/m²·día)', fontweight='bold', fontsize=12)
ax3.set_title('COMPARACIÓN DE ENERGÍA SOLAR ANUAL – PUNO (2015–2025)', fontsize=14, fontweight='bold', pad=15)
ax3.set_xticks(x)
ax3.set_xticklabels(AÑOS, rotation=0)
ax3.legend(loc='upper left', fontsize=10, framealpha=0.95)
ax3.grid(True, alpha=0.3, axis='y')
ax3.set_ylim(5.90, 6.10)

# TABLA COMPARATIVA
ax4 = fig.add_subplot(gs[2, :])
ax4.axis('off')
tabla_data = [
    ['MAGNITUD', 'HORIZONTAL', 'PANEL ÓPTIMO', 'DIFERENCIA'],
    ['Radiación (kWh/m²·día)', f'{RADIACION_HORIZONTAL:.4f}', f'{RADIACION_MAXIMA:.4f}', f'+{MEJORA_PORCENTUAL:.2f}%'],
    ['Energía anual (kWh/m²·año)', f'{ENERGIA_ANUAL_HORIZONTAL:.1f}', f'{ENERGIA_ANUAL_OPTIMA:.1f}', f'+{MEJORA_PORCENTUAL:.2f}%'],
    ['Ángulo óptimo (°)', '0° (horizontal)', f'{ANGULO_OPTIMO}°', '—'],
    ['Incremento anual estimado', '—', f'+{MEJORA_ENERGIA_ANUAL:.2f} kWh/m²', '—']
]
tabla = ax4.table(cellText=tabla_data, cellLoc='center', loc='center', colWidths=[0.35, 0.22, 0.22, 0.21])
tabla.auto_set_font_size(False)
tabla.set_fontsize(11)
tabla.scale(1, 3)
for i in range(len(tabla_data)):
    for j in range(len(tabla_data[0])):
        cell = tabla[(i, j)]
        if i == 0:
            cell.set_facecolor('#1E90FF')
            cell.set_text_props(weight='bold', color='white', fontsize=12)
            cell.set_height(0.08)
        else:
            cell.set_facecolor('#F0F8FF' if i % 2 == 0 else 'white')
            cell.set_edgecolor('#CCCCCC')
            cell.set_linewidth(1.5)
            if j == 2:
                cell.set_text_props(weight='bold', color='#006400')
            if j == 3 and '+' in str(tabla_data[i][j]):
                cell.set_text_props(weight='bold', color='#FF4500')

# RESUMEN FINAL
resumen = (
    f'═══════════════════════════════════════════════════════════════════\n'
    f'                        RESULTADOS FINALES\n'
    f'═══════════════════════════════════════════════════════════════════\n'
    f'  • Radiación horizontal promedio: {RADIACION_HORIZONTAL} kWh/m²·día\n'
    f'  • Ángulo óptimo: {ANGULO_OPTIMO}°\n'
    f'  • Radiación máxima simulada: {RADIACION_MAXIMA:.4f} kWh/m²·día\n'
    f'  • Energía anual equivalente: {ENERGIA_ANUAL_OPTIMA:.2f} kWh/m²·año\n'
    f'  • Incremento estimado: +{MEJORA_PORCENTUAL:.2f}% (+{MEJORA_ENERGIA_ANUAL:.2f} kWh/m²·año)\n'
    f'───────────────────────────────────────────────────────────────────\n'
    f'  CONCLUSIÓN:\n'
    f'  La inclinación óptima coincide aproximadamente con la latitud\n'
    f'  de Puno (~{LATITUD_ABS:.0f}°), maximizando la captación solar anual.\n'
    f'  El factor de corrección cos(θ-φ) es máximo cuando θ ≈ φ.\n'
    f'═══════════════════════════════════════════════════════════════════'
)
fig.text(0.5, 0.01, resumen, ha='center', va='bottom', fontsize=10, family='monospace',
         bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.9, edgecolor='orange', linewidth=2))

plt.tight_layout(rect=[0, 0.12, 1, 0.96])

# GUARDAR Y MOSTRAR
nombre_archivo = 'analisis_inclinacion_puno.png'
plt.savefig(nombre_archivo, dpi=300, bbox_inches='tight', facecolor='white')
print(f"\nFigura guardada como: {nombre_archivo}")

# MOSTRAR RESULTADOS EN CONSOLA
print("\n" + resumen)
print("\nTABLA DE RADIACIONES POR ÁNGULO:")
print("─" * 50)
print(f"{'Ángulo (°)':<15} {'Radiación (kWh/m²·día)':<25} {'Eficiencia (%)'}")
print("─" * 50)
for ang, rad in zip(INCLINACIONES, radiaciones_calculadas):
    efic = (rad / RADIACION_MAXIMA) * 100
    marcador = " *" if ang == ANGULO_OPTIMO else ""
    print(f"{ang:<15} {rad:<25.4f} {efic:>6.2f}%{marcador}")
print("─" * 50)

print("\nMostrando visualización...")
plt.show()
print("\nAnálisis completado exitosamente!")
print("=" * 70)