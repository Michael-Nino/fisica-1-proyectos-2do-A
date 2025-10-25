# tiro_parabolico.py
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# --- Configuración ---
st.set_page_config(page_title="Tiro Parabólico", layout="centered")
st.title("Simulación de Tiro Parabólico Ideal")
st.markdown("**Física I - UNAP** | Dany Harian Guzmán Fuentes")

# --- Sliders ---
col1, col2 = st.columns(2)
with col1:
    v0 = st.slider("Velocidad inicial (m/s)", 10.0, 100.0, 50.0, 1.0)
    angulo = st.slider("Ángulo (°)", 0.0, 90.0, 45.0, 1.0)
with col2:
    g = st.slider("Gravedad (m/s²)", 1.0, 20.0, 9.81, 0.1)

# --- Cálculos ---
theta = np.radians(angulo)
vx = v0 * np.cos(theta)
vy = v0 * np.sin(theta)
t_vuelo = 2 * vy / g
t = np.linspace(0, t_vuelo, 200)
x = vx * t
y = vy * t - 0.5 * g * t**2
y = np.maximum(y, 0)  # Evita valores negativos

# --- Gráfico 1: Trayectoria ---
fig1, ax1 = plt.subplots(figsize=(10, 6))
ax1.plot(x, y, 'b-', linewidth=2, label='Trayectoria')
ax1.plot(x[-1], y[-1], 'ro', markersize=8, label='Impacto')
ax1.set_xlabel("Distancia (m)")
ax1.set_ylabel("Altura (m)")
ax1.set_title("Trayectoria del Proyectil")
ax1.grid(True, alpha=0.3)
ax1.legend()
st.pyplot(fig1)

# --- Gráfico 2: Altura vs Tiempo ---
fig2, ax2 = plt.subplots(figsize=(9, 5))
ax2.plot(t, y, 'g-', linewidth=2, label='Altura')
ax2.set_xlabel("Tiempo (s)")
ax2.set_ylabel("Altura (m)")
ax2.set_title("Altura vs Tiempo")
ax2.grid(True, alpha=0.3)
ax2.legend()
st.pyplot(fig2)

# --- Resultados ---
alcance = x[-1]
altura_max = max(y)
st.success(f"""
**Resultados:**
- **Alcance máximo**: {alcance:.2f} m
- **Altura máxima**: {altura_max:.2f} m
- **Tiempo de vuelo**: {t_vuelo:.2f} s
""")

# --- Exportar CSV ---
if st.button("Exportar datos a CSV"):
    df = pd.DataFrame({'Tiempo (s)': t, 'X (m)': x, 'Y (m)': y})
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="Descargar trayectoria.csv",
        data=csv,
        file_name="trayectoria.csv",
        mime="text/csv"
    )
    st.success("¡CSV listo para descargar!")