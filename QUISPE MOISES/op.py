# mruv_tk_axes.py
# Simulación MRUV con ejes y marcas para las gráficas
# Ejecutar: python mruv_tk_axes.py

import math
import tkinter as tk
from tkinter import ttk

# Parámetros del MRUV (modifica según sea necesario)
x0 = 0.0       # posición inicial (m)
v0 = 2.0       # velocidad inicial (m/s)
a_const = -0.8 # aceleración constante (m/s^2)
T = 10.0       # tiempo total (s)
dt = 0.02      # paso temporal (s)

# Generar vectores de tiempo y resultados 
def generar_datos(x0, v0, a, T, dt):
    t = []
    x = []
    v = []
    a_list = []
    n = int(math.floor(T / dt)) + 1
    for i in range(n):
        ti = i * dt
        vi = v0 + a * ti
        xi = x0 + v0 * ti + 0.5 * a * ti * ti
        t.append(ti)
        v.append(vi)
        x.append(xi)
        a_list.append(a)
    return t, x, v, a_list

t, x_vals, v_vals, a_vals = generar_datos(x0, v0, a_const, T, dt)

# Configuración de la ventana tkinter
WIDTH = 1000
HEIGHT = 600
PAD = 10

root = tk.Tk()
root.title("Simulación MRUV - ejes y marcas")

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="white")
canvas.pack()

# División visual: área superior para animación, inferior para gráficas
anim_h = int(HEIGHT * 0.35)
graphs_h = HEIGHT - anim_h - PAD

# Ejes para animación
anim_area = (PAD, PAD, WIDTH - PAD, PAD + anim_h)
# Ejes para gráficos
graphs_area = (PAD, PAD + anim_h + PAD, WIDTH - PAD, HEIGHT - PAD)

# Dibujar bordes
canvas.create_rectangle(*anim_area, outline="black")
canvas.create_rectangle(*graphs_area, outline="black")

# Mapeo de coordenadas (valor -> píxeles)
def mapa_linear(val, vmin, vmax, pmin, pmax):
    if vmax == vmin:
        return (pmin + pmax) / 2
    ratio = (val - vmin) / (vmax - vmin)
    return pmin + ratio * (pmax - pmin)

# Rango de datos y márgenes
x_min = min(x_vals)
x_max = max(x_vals)
# añadir margen
x_span = x_max - x_min if x_max != x_min else 1.0
x_min -= 0.1 * x_span
x_max += 0.1 * x_span

v_min = min(v_vals)
v_max = max(v_vals)
v_span = v_max - v_min if v_max != v_min else 1.0
v_min -= 0.1 * v_span
v_max += 0.1 * v_span

a_min = min(a_vals)
a_max = max(a_vals)
a_span = a_max - a_min if a_max != a_min else 1.0
a_min -= 0.1 * a_span
a_max += 0.1 * a_span

# Para mostrar las tres curvas en la misma escala vertical, combinar rangos
y_min = min(x_min, v_min, a_min)
y_max = max(x_max, v_max, a_max)

t_min = t[0]
t_max = t[-1]

# Preparar área interna de gráficas (márgenes para etiquetas)
g_left = graphs_area[0] + 60
g_right = graphs_area[2] - 20
g_top = graphs_area[1] + 20
g_bottom = graphs_area[3] - 50

# Etiquetas y títulos
canvas.create_text((anim_area[0] + anim_area[2]) // 2, anim_area[1] + 12,
                   text="Animación (posición en línea)", font=("Arial", 12, "bold"))
canvas.create_text(g_left + 60, g_top - 12,
                   text="Gráficas: posición (azul), velocidad (verde), aceleración (rojo)", anchor="w", font=("Arial", 10))

# Función para convertir listas a coordenadas de píxeles
def datos_a_coordenadas(t_list, y_list, tmin, tmax, ymin, ymax, px_left, px_right, py_top, py_bottom):
    coords = []
    for i in range(len(t_list)):
        tx = mapa_linear(t_list[i], tmin, tmax, px_left, px_right)
        # invertir eje y para tkinter
        ty = mapa_linear(y_list[i], ymin, ymax, py_bottom, py_top)
        coords.append((tx, ty))
    return coords

coords_x = datos_a_coordenadas(t, x_vals, t_min, t_max, y_min, y_max, g_left, g_right, g_top, g_bottom)
coords_v = datos_a_coordenadas(t, v_vals, t_min, t_max, y_min, y_max, g_left, g_right, g_top, g_bottom)
coords_a = datos_a_coordenadas(t, a_vals, t_min, t_max, y_min, y_max, g_left, g_right, g_top, g_bottom)

# Dibujar ejes X e Y con marcas y etiquetas numéricas
canvas.create_line(g_left, g_top, g_left, g_bottom, fill="black", width=1)  # eje Y
canvas.create_line(g_left, g_bottom, g_right, g_bottom, fill="black", width=1)  # eje X

# Marcas Y (n marcas razonables)
def dibujar_marcas_y(ymin, ymax, px_x, py_top, py_bottom, n=6):
    span = ymax - ymin
    if span == 0:
        span = 1.0
    # elegir paso "bonito" aproximado
    step = span / (n - 1)
    for i in range(n):
        yval = ymin + i * step
        ypix = mapa_linear(yval, ymin, ymax, py_bottom, py_top)
        canvas.create_line(px_x - 6, ypix, px_x, ypix, fill="black")
        canvas.create_text(px_x - 10, ypix, text=f"{yval:.2f}", anchor="e", font=("Arial", 8))

# Marcas X (tiempo)
def dibujar_marcas_x(tmin, tmax, py_y, px_left, px_right, n=6):
    span = tmax - tmin
    if span == 0:
        span = 1.0
    step = span / (n - 1)
    for i in range(n):
        tval = tmin + i * step
        xpix = mapa_linear(tval, tmin, tmax, px_left, px_right)
        canvas.create_line(xpix, py_y, xpix, py_y + 6, fill="black")
        canvas.create_text(xpix, py_y + 18, text=f"{tval:.2f}", font=("Arial", 8))

# Dibujar marcas y etiquetas
dibujar_marcas_y(y_min, y_max, g_left, g_top, g_bottom, n=7)
dibujar_marcas_x(t_min, t_max, g_bottom, g_left, g_right, n=9)

# Etiquetas de ejes
canvas.create_text((g_left + g_right) // 2, g_bottom + 36, text="t (s)", font=("Arial", 10))
canvas.create_text(g_left - 36, (g_top + g_bottom) // 2, text="y (m o m/s)", angle=90, font=("Arial", 10))

# Dibujar cuadrícula horizontal ligera para facilitar lectura
def dibujar_grid_horizontal(ymin, ymax, px_x, py_top, py_bottom, n=7):
    span = ymax - ymin
    if span == 0:
        span = 1.0
    step = span / (n - 1)
    for i in range(n):
        yval = ymin + i * step
        ypix = mapa_linear(yval, ymin, ymax, py_bottom, py_top)
        canvas.create_line(px_x, ypix, g_right, ypix, fill="#e8e8e8")

dibujar_grid_horizontal(y_min, y_max, g_left, g_top, g_bottom, n=7)

# Función para dibujar curvas suavizadas
def dibujar_curva(coords, color, ancho=2):
    if len(coords) < 2:
        return None
    flat = []
    for (xx, yy) in coords:
        flat.extend([xx, yy])
    return canvas.create_line(*flat, fill=color, width=ancho, smooth=True)

# Dibujar curvas
curve_pos_id = dibujar_curva(coords_x, color="blue", ancho=2)
curve_vel_id = dibujar_curva(coords_v, color="green", ancho=2)
curve_acc_id = dibujar_curva(coords_a, color="red", ancho=2)

# Leyenda simple
legend_x = g_right - 150
legend_y = g_top + 8
canvas.create_rectangle(legend_x - 6, legend_y - 12, legend_x + 140, legend_y + 60, outline="#cccccc", fill="#ffffff")
canvas.create_line(legend_x + 8, legend_y, legend_x + 36, legend_y, fill="blue", width=3)
canvas.create_text(legend_x + 46, legend_y, text="posición x(t) [m]", anchor="w", font=("Arial", 9))
canvas.create_line(legend_x + 8, legend_y + 18, legend_x + 36, legend_y + 18, fill="green", width=3)
canvas.create_text(legend_x + 46, legend_y + 18, text="velocidad v(t) [m/s]", anchor="w", font=("Arial", 9))
canvas.create_line(legend_x + 8, legend_y + 36, legend_x + 36, legend_y + 36, fill="red", width=3)
canvas.create_text(legend_x + 46, legend_y + 36, text="aceleración a(t) [m/s^2]", anchor="w", font=("Arial", 9))

# Animación del punto a lo largo del eje horizontal dentro del área de animación
anim_x0 = anim_area[0] + 20
anim_x1 = anim_area[2] - 20
anim_y = (anim_area[1] + anim_area[3]) // 2

# pista
canvas.create_line(anim_x0, anim_y, anim_x1, anim_y, fill="#cccccc", width=4)
# textos informativos
txt_time = canvas.create_text(anim_area[0] + 80, anim_area[3] - 12, text="t=0.00 s", anchor="w", font=("Arial", 10))
txt_pos = canvas.create_text(anim_area[0] + 260, anim_area[3] - 12, text="x=0.00 m", anchor="w", font=("Arial", 10))
txt_vel = canvas.create_text(anim_area[0] + 430, anim_area[3] - 12, text="v=0.00 m/s", anchor="w", font=("Arial", 10))

# objeto (círculo)
obj_radius = 8
obj_xpix = mapa_linear(x_vals[0], x_min, x_max, anim_x0, anim_x1)
obj = canvas.create_oval(obj_xpix - obj_radius, anim_y - obj_radius, obj_xpix + obj_radius, anim_y + obj_radius, fill="orange")

# marcadores sobre las curvas
marker_pos = canvas.create_oval(coords_x[0][0] - 3, coords_x[0][1] - 3, coords_x[0][0] + 3, coords_x[0][1] + 3, fill="blue")
marker_vel = canvas.create_oval(coords_v[0][0] - 3, coords_v[0][1] - 3, coords_v[0][0] + 3, coords_v[0][1] + 3, fill="green")
marker_acc = canvas.create_oval(coords_a[0][0] - 3, coords_a[0][1] - 3, coords_a[0][0] + 3, coords_a[0][1] + 3, fill="red")

index = 0
max_index = len(t) - 1
running = True

def actualizar_frame():
    global index, running
    if not running:
        return
    if index > max_index:
        running = False
        return
    # actualizar animación
    xpix = mapa_linear(x_vals[index], x_min, x_max, anim_x0, anim_x1)
    canvas.coords(obj, xpix - obj_radius, anim_y - obj_radius, xpix + obj_radius, anim_y + obj_radius)
    # textos
    canvas.itemconfigure(txt_time, text=f"t={t[index]:.2f} s")
    canvas.itemconfigure(txt_pos, text=f"x={x_vals[index]:.3f} m")
    canvas.itemconfigure(txt_vel, text=f"v={v_vals[index]:.3f} m/s")
    # marcadores en gráficas
    cx, cy = coords_x[index]
    canvas.coords(marker_pos, cx - 3, cy - 3, cx + 3, cy + 3)
    cvx, cvy = coords_v[index]
    canvas.coords(marker_vel, cvx - 3, cvy - 3, cvx + 3, cvy + 3)
    cax, cay = coords_a[index]
    canvas.coords(marker_acc, cax - 3, cay - 3, cax + 3, cay + 3)
    index += 1
    root.after(int(dt * 1000), actualizar_frame)

# controles: iniciar / pausar / reiniciar
def toggle_run():
    global running
    running = not running
    if running:
        actualizar_frame()

def reiniciar():
    global index, running
    index = 0
    running = True
    # reset
    canvas.coords(obj, mapa_linear(x_vals[0], x_min, x_max, anim_x0, anim_x1) - obj_radius,
                       anim_y - obj_radius,
                       mapa_linear(x_vals[0], x_min, x_max, anim_x0, anim_x1) + obj_radius,
                       anim_y + obj_radius)
    canvas.itemconfigure(txt_time, text=f"t={t[0]:.2f} s")
    canvas.itemconfigure(txt_pos, text=f"x={x_vals[0]:.3f} m")
    canvas.itemconfigure(txt_vel, text=f"v={v_vals[0]:.3f} m/s")
    canvas.coords(marker_pos, coords_x[0][0] - 3, coords_x[0][1] - 3, coords_x[0][0] + 3, coords_x[0][1] + 3)
    canvas.coords(marker_vel, coords_v[0][0] - 3, coords_v[0][1] - 3, coords_v[0][0] + 3, coords_v[0][1] + 3)
    canvas.coords(marker_acc, coords_a[0][0] - 3, coords_a[0][1] - 3, coords_a[0][0] + 3, coords_a[0][1] + 3)
    actualizar_frame()

# botones
frame_controls = ttk.Frame(root)
frame_controls.pack(pady=6)
btn_toggle = ttk.Button(frame_controls, text="Iniciar / Pausar", command=toggle_run)
btn_toggle.grid(row=0, column=0, padx=6)
btn_reset = ttk.Button(frame_controls, text="Reiniciar", command=reiniciar)
btn_reset.grid(row=0, column=1, padx=6)

# iniciar
root.after(200, actualizar_frame)
root.mainloop()
