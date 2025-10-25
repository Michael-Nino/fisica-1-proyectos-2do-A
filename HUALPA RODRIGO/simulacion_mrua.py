import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import csv

class ProyectilMRUA(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Simulación MRUA de Proyectil")
        self.geometry("1200x900")
        self.configure(bg="#f5f5f5")
        self._crear_widgets()
        self.after_id = None

    def _crear_widgets(self):
        frame_inputs = ttk.LabelFrame(self, text="Parámetros de Simulación", padding=10)
        frame_inputs.pack(side=tk.TOP, fill=tk.X, padx=10, pady=10)

        ttk.Label(frame_inputs, text="Velocidad inicial v₀ (m/s):").grid(row=0, column=0, padx=5, pady=5)
        self.entry_v0 = ttk.Entry(frame_inputs, width=10); self.entry_v0.insert(0, "50"); self.entry_v0.grid(row=0, column=1)

        ttk.Label(frame_inputs, text="Aceleración a (m/s²):").grid(row=0, column=2, padx=5, pady=5)
        self.entry_a = ttk.Entry(frame_inputs, width=10); self.entry_a.insert(0, "10"); self.entry_a.grid(row=0, column=3)

        ttk.Label(frame_inputs, text="Tiempo total t (s):").grid(row=1, column=0, padx=5, pady=5)
        self.entry_t = ttk.Entry(frame_inputs, width=10); self.entry_t.insert(0, "5"); self.entry_t.grid(row=1, column=1)

        ttk.Label(frame_inputs, text="Paso Δt (s):").grid(row=1, column=2, padx=5, pady=5)
        self.entry_dt = ttk.Entry(frame_inputs, width=10); self.entry_dt.insert(0, "0.05"); self.entry_dt.grid(row=1, column=3)

        btn_frame = ttk.Frame(frame_inputs); btn_frame.grid(row=2, column=0, columnspan=4, pady=10)
        ttk.Button(btn_frame, text="Simular", command=self.on_simular).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Guardar CSV", command=self.on_guardar).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Limpiar", command=self.on_limpiar).pack(side=tk.LEFT, padx=5)

        # Canvas para el proyectil
        self.canvas_sim = tk.Canvas(self, bg="white", height=150)
        self.canvas_sim.pack(fill=tk.X, padx=10, pady=10)

        # Descripción
        self.text_descripcion = tk.Text(self, height=8, wrap=tk.WORD, font=("Arial",12))
        self.text_descripcion.pack(fill=tk.BOTH, expand=False, padx=10, pady=5)

        # Canvas para gráficas
        self.fig, self.axes = plt.subplots(3,1, figsize=(8,8))
        self.fig.subplots_adjust(hspace=0.8)
        self.canvas_graf = FigureCanvasTkAgg(self.fig, master=self)
        self.canvas_graf.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    def on_simular(self):
        try:
            self.v0 = float(self.entry_v0.get())
            self.a = float(self.entry_a.get())
            self.t_total = float(self.entry_t.get())
            self.dt = float(self.entry_dt.get())
        except:
            messagebox.showerror("Error","Valores inválidos")
            return

        self.t = np.arange(0, self.t_total+self.dt, self.dt)
        self.x = self.v0*self.t + 0.5*self.a*self.t**2
        self.v = self.v0 + self.a*self.t
        self.a_arr = np.full_like(self.t,self.a)
        self.frame = 0

        self.canvas_sim.delete("all")
        self.proyectil = self.canvas_sim.create_oval(0,50,20,70, fill="red")  # proyectil inicial
        self.text_descripcion.delete("1.0", tk.END)

        # Configurar gráficas
        for ax in self.axes: ax.clear()
        self.axes[0].set_title("Posición x(t)"); self.axes[0].set_xlabel("Tiempo (s)"); self.axes[0].set_ylabel("Posición (m)"); self.axes[0].grid(True)
        self.axes[1].set_title("Velocidad v(t)"); self.axes[1].set_xlabel("Tiempo (s)"); self.axes[1].set_ylabel("Velocidad (m/s)"); self.axes[1].grid(True)
        self.axes[2].set_title("Aceleración a(t)"); self.axes[2].set_xlabel("Tiempo (s)"); self.axes[2].set_ylabel("Aceleración (m/s²)"); self.axes[2].grid(True)

        self.line_x, = self.axes[0].plot([], [], color='blue')
        self.line_v, = self.axes[1].plot([], [], color='orange')
        self.line_a, = self.axes[2].plot([], [], color='green')

        self._animar()

    def _animar(self):
        if self.frame >= len(self.t):
            return

        # Actualizar proyectil
        canvas_width = self.canvas_sim.winfo_width()
        x_pos = self.x[self.frame] / max(self.x) * (canvas_width-20)
        self.canvas_sim.coords(self.proyectil, x_pos,50, x_pos+20,70)

        # Actualizar gráficas
        self.line_x.set_data(self.t[:self.frame+1], self.x[:self.frame+1])
        self.line_v.set_data(self.t[:self.frame+1], self.v[:self.frame+1])
        self.line_a.set_data(self.t[:self.frame+1], self.a_arr[:self.frame+1])
        for ax in self.axes: ax.relim(); ax.autoscale_view()
        self.canvas_graf.draw_idle()

        # Actualizar texto
        desc = f"t={self.t[self.frame]:.2f}s, x={self.x[self.frame]:.2f} m, v={self.v[self.frame]:.2f} m/s, a={self.a_arr[self.frame]:.2f} m/s²\n"
        self.text_descripcion.insert(tk.END, desc)
        self.text_descripcion.see(tk.END)

        self.frame += 1
        self.after_id = self.after(int(self.dt*1000), self._animar)

    def on_guardar(self):
        if not hasattr(self,'t'):
            messagebox.showinfo("Sin datos","Primero simula")
            return
        path = filedialog.asksaveasfilename(defaultextension=".csv",filetypes=[("CSV","*.csv")])
        if not path: return
        with open(path,"w",newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["t(s)","x(m)","v(m/s)","a(m/s²)"])
            for ti, xi, vi, ai in zip(self.t,self.x,self.v,self.a_arr):
                writer.writerow([ti,xi,vi,ai])
        messagebox.showinfo("Guardado","Datos guardados con éxito")

    def on_limpiar(self):
        if self.after_id: self.after_cancel(self.after_id)
        self.canvas_sim.delete("all")
        for ax in self.axes: ax.clear()
        self.canvas_graf.draw_idle()
        self.text_descripcion.delete("1.0",tk.END)

if __name__=="__main__":
    app = ProyectilMRUA()
    app.mainloop()
