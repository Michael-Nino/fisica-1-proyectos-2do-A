# =============================================================
# SIMULADOR DE CAÍDA LIBRE EN TIEMPO REAL (VERSIÓN FINAL + FIX)
# Autor: [Tu Nombre]
# Curso: Física I
# =============================================================

import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from matplotlib.widgets import TextBox, Button
import numpy as np
import math
import time

# -----------------------
# FUNCIONES AUXILIARES
# -----------------------
def calcular_tiempo_caida(h0, v0, g):
    """Calcula el tiempo de caída (resuelve h = 0)."""
    A = -0.5 * g
    B = v0
    C = h0
    disc = B**2 - 4*A*C
    if disc < 0:
        return None
    r1 = (-B + math.sqrt(disc)) / (2*A)
    r2 = (-B - math.sqrt(disc)) / (2*A)
    positivos = [r for r in [r1, r2] if r > 0]
    return min(positivos) if positivos else None

def limpiar_textos():
    for label in ax_anim.texts:
        if getattr(label, "get_gid", lambda: None)() == "info":
            label.remove()

# -----------------------
# FUNCIÓN PRINCIPAL DE SIMULACIÓN
# -----------------------
def simular(event):
    try:
        h0 = float(text_h.text)
        v0 = float(text_v.text)
        g = float(text_g.text)
    except ValueError:
        print("❌ Ingrese valores numéricos válidos.")
        return

    if h0 <= 0 or g <= 0:
        print("❌ La altura y la gravedad deben ser positivas.")
        return

    limpiar_textos()

    # Calcular tiempo total de caída
    t_total = calcular_tiempo_caida(h0, v0, g)
    if t_total is None:
        print("❌ No se puede calcular el tiempo de caída.")
        return

    # Curvas teóricas
    dt = 0.01
    t = np.arange(0, t_total + dt, dt)
    y = h0 + v0*t - 0.5*g*t**2
    y = np.maximum(y, 0)
    a = -g * np.ones_like(t)

    # Gráfica posición-tiempo
    ax_pos.clear()
    ax_pos.plot(t, y, color='dodgerblue', linewidth=2)
    ax_pos.set_title("Posición vs Tiempo", fontsize=11, color='navy')
    ax_pos.set_xlabel("Tiempo (s)", fontsize=10)
    ax_pos.set_ylabel("Altura (m)", fontsize=10)
    ax_pos.grid(True)

    # Gráfica aceleración-posicion
    ax_acel.clear()
    ax_acel.plot(y, a, color='crimson', linewidth=2)
    ax_acel.set_title("Aceleración vs Posición", fontsize=11, color='darkred')
    ax_acel.set_xlabel("Altura (m)", fontsize=10)
    ax_acel.set_ylabel("Aceleración (m/s²)", fontsize=10)
    ax_acel.grid(True)

    # Configurar área de animación
    ax_anim.set_xlim(-1, 1)
    ax_anim.set_ylim(0, 105)
    punto.set_data([0], [h0])
    fig.canvas.draw_idle()

    # Textos informativos
    tiempo_text = ax_anim.text(
        0.02, 0.96, "", transform=ax_anim.transAxes,
        fontsize=12, color='black', va="top", ha="left",
        gid="info", bbox=dict(facecolor='white', alpha=0.8, boxstyle="round,pad=0.3")
    )
    vel_text = ax_anim.text(
        0.65, 0.96, "", transform=ax_anim.transAxes,
        fontsize=12, color='black', va="top", ha="left",
        gid="info", bbox=dict(facecolor='white', alpha=0.8, boxstyle="round,pad=0.3")
    )

    # Animación en tiempo real
    t_inicio = time.time()
    ti = 0.0
    while ti <= t_total:
        yi = h0 + v0*ti - 0.5*g*ti**2
        if yi < 0:
            yi = 0
        vi = v0 - g*ti

        punto.set_data([0], [yi])
        tiempo_text.set_text(f"Tiempo: {ti:.2f} s")
        vel_text.set_text(f"Velocidad: {vi:.2f} m/s")
        plt.pause(0.01)

        ti = time.time() - t_inicio

    # Mostrar esfera en el suelo y mantenerla visible
    punto.set_data([0], [0])
    tiempo_text.set_text(f"Tiempo total: {t_total:.2f} s (impacto)")
    vel_final = v0 - g*t_total
    vel_text.set_text(f"Velocidad final: {vel_final:.2f} m/s")
    fig.canvas.draw_idle()
    plt.pause(1.5)

    print("\n=== RESULTADOS ===")
    print(f"Altura inicial: {h0:.2f} m")
    print(f"Tiempo total: {t_total:.2f} s")
    print(f"Velocidad final: {vel_final:.2f} m/s")
    print("===================\n")

# -----------------------
# FUNCIÓN LIMPIAR
# -----------------------
def limpiar(event):
    text_h.set_val("100")
    text_v.set_val("0")
    text_g.set_val("9.8")
    
    # Limpiar gráficos
    ax_anim.cla()
    ax_pos.cla()
    ax_acel.cla()
    
    # Redibujar ejes principales
    ax_anim.set_title("Animación de la Caída Libre", color='navy', fontsize=13)
    ax_anim.set_xlabel("Eje X (m)", fontsize=10)
    ax_anim.set_ylabel("Altura (m)", fontsize=10)
    ax_anim.set_xlim(-1, 1)
    ax_anim.set_ylim(0, 105)
    ax_anim.grid(True, linestyle="--", alpha=0.4)
    
    # Volver a dibujar la esfera (corrección clave 🔧)
    global punto
    punto, = ax_anim.plot([0], [0], 'o', color='orange', markersize=14)
    
    fig.canvas.draw_idle()

# -----------------------
# INTERFAZ PRINCIPAL
# -----------------------
fig = plt.figure(figsize=(10, 8))
import matplotlib.gridspec as gridspec
gs = gridspec.GridSpec(3, 2, height_ratios=[3, 1.5, 1.5])

ax_anim = fig.add_subplot(gs[0, :])
ax_pos = fig.add_subplot(gs[1, 0])
ax_acel = fig.add_subplot(gs[1, 1])

ax_anim.set_title("Animación de la Caída Libre", fontsize=13, color='navy')
ax_anim.set_xlabel("Eje X (m)", fontsize=10)
ax_anim.set_ylabel("Altura (m)", fontsize=10)
punto, = ax_anim.plot([0], [0], 'o', color='orange', markersize=14)

# Entradas reorganizadas
axbox_h = plt.axes([0.12, 0.03, 0.22, 0.045])
axbox_v = plt.axes([0.42, 0.03, 0.22, 0.045])
axbox_g = plt.axes([0.72, 0.03, 0.22, 0.045])

text_h = TextBox(axbox_h, 'Altura (m):', initial="100")
text_v = TextBox(axbox_v, 'Velocidad inicial (m/s):', initial="0")
text_g = TextBox(axbox_g, 'g (m/s²):', initial="9.8")

# Botones
ax_button = plt.axes([0.05, 0.03, 0.06, 0.045])
ax_clear = plt.axes([0.92, 0.03, 0.06, 0.045])
btn_simular = Button(ax_button, 'Simular', color='lightgreen', hovercolor='lime')
btn_limpiar = Button(ax_clear, 'Limpiar', color='lightcoral', hovercolor='red')

btn_simular.on_clicked(simular)
btn_limpiar.on_clicked(limpiar)

plt.tight_layout(rect=[0, 0.08, 1, 1])
plt.show()