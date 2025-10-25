# SIMULACIÓN COMPLETA: CARRO EN RAMPA INCLINADA
# Física I - Universidad Nacional del Altiplano

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.integrate import odeint
import pandas as pd

# Estilo gráfico
sns.set_style("darkgrid")  # Aplica el estilo directamente desde seaborn
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 12
plt.rcParams['lines.linewidth'] = 2

# Parámetros físicos
m = 2.0                # Masa (kg)
g = 9.81               # Gravedad (m/s^2)
theta = np.radians(30) # Ángulo en radianes
mu = 0.2               # Coef. fricción
Fa = 5.0               # Fuerza aplicada (N)
t_max = 10.0           # Tiempo total (s)
dt = 0.01              # Paso de integración
t = np.arange(0, t_max, dt)

# Función general para resolver el sistema
def modelo(y, t, m, g, theta, mu, Fa, incluir_friccion, incluir_fuerza):
    x, v = y
    friccion = mu * m * g * np.cos(theta) if incluir_friccion else 0.0
    fuerza = Fa if incluir_fuerza else 0.0
    a = (fuerza - friccion - m * g * np.sin(theta)) / m
    return [v, a]

# Condiciones iniciales
y0 = [0.0, 0.0]

# Simulaciones
casos = {
    "ideal": (False, False),
    "friccion": (True, False),
    "friccion_fuerza": (True, True)
}

resultados = {}

for nombre, (fric, fuerza) in casos.items():
    sol = odeint(modelo, y0, t, args=(m, g, theta, mu, Fa, fric, fuerza))
    x = sol[:, 0]
    v = sol[:, 1]
    Ec = 0.5 * m * v**2
    Ep = m * g * x * np.sin(theta)
    Em = Ec + Ep
    Ed = Em[0] - Em if fric else np.zeros_like(Em)
    resultados[nombre] = {
        "x": x, "v": v, "Ec": Ec, "Ep": Ep, "Em": Em, "Ed": Ed
    }

    # Exportar CSV
    df = pd.DataFrame({
        "t (s)": t,
        "x (m)": x,
        "v (m/s)": v,
        "Ec (J)": Ec,
        "Ep (J)": Ep,
        "Em (J)": Em,
        "Ed (J)": Ed
    })
    df.to_csv(f"simulacion_{nombre}.csv", index=False)

# 📊 Visualizaciones
def graficar(variable, ylabel, titulo):
    plt.figure()
    for nombre in resultados:
        plt.plot(t, resultados[nombre][variable], label=nombre)
    plt.xlabel("Tiempo (s)")
    plt.ylabel(ylabel)
    plt.title(titulo)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

graficar("x", "Desplazamiento (m)", "Desplazamiento vs Tiempo")
graficar("v", "Velocidad (m/s)", "Velocidad vs Tiempo")
graficar("Em", "Energía Mecánica (J)", "Energía Mecánica vs Tiempo")
graficar("Ed", "Energía Disipada (J)", "Energía Disipada vs Tiempo")
