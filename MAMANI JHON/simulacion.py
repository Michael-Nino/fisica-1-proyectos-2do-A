"""
Cálculo de la inclinación óptima anual para Puno (Perú)
usando datos horarios NASA POWER y pvlib.
"""

import requests
import pandas as pd
import numpy as np
import pvlib
import matplotlib.pyplot as plt
import os

# Parámetros del sitio (Puno)
LAT = -15.84
LON = -70.02
START = "20240101"
END = "20241231"
TIMEZONE = "UTC"
CSV_FILE = "Puno_2024_hourly.csv"

# ---------------------------------------------------------------------
# Función para descargar datos NASA POWER
# ---------------------------------------------------------------------
def fetch_power_csv(lat, lon, start, end, fname):
    base = "https://power.larc.nasa.gov/api/temporal/hourly/point"
    params = {
        "parameters": "ALLSKY_SFC_SW_DWN,ALLSKY_SFC_SW_DNI,ALLSKY_SFC_SW_DIFF",
        "community": "RE",
        "longitude": str(lon),
        "latitude": str(lat),
        "start": start,
        "end": end,
        "format": "CSV"
    }
    print("📡 Descargando datos desde NASA POWER...")
    r = requests.get(base, params=params, timeout=120)
    r.raise_for_status()
    with open(fname, "wb") as f:
        f.write(r.content)
    print(f"✅ Datos guardados en '{fname}'")

# ---------------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------------
def main():
    # Verificar si el archivo ya existe; si no, descargarlo
    if not os.path.exists(CSV_FILE):
        fetch_power_csv(LAT, LON, START, END, CSV_FILE)

    print("📊 Procesando datos...")
    df = pd.read_csv(CSV_FILE, skiprows=13)

    # Preprocesamiento de tiempo
    df['TIMESTAMP'] = pd.to_datetime(
        df['YEAR'].astype(str)
        + df['MO'].astype(str).str.zfill(2)
        + df['DY'].astype(str).str.zfill(2)
        + df['HR'].astype(str).str.zfill(2),
        format='%Y%m%d%H'
    )
    df = df.set_index('TIMESTAMP')

    # Renombrar columnas
    df = df.rename(columns={
        'ALLSKY_SFC_SW_DWN': 'GHI',
        'ALLSKY_SFC_SW_DNI': 'DNI',
        'ALLSKY_SFC_SW_DIFF': 'DHI'
    })
    df = df[['GHI', 'DNI', 'DHI']].astype(float)

    # Crear objeto de ubicación y calcular posición solar
    location = pvlib.location.Location(LAT, LON, tz=TIMEZONE)
    solpos = location.get_solarposition(df.index)

    # Barrido de inclinaciones (0°–60°)
    tilts = np.arange(0, 61, 0.5)
    energies = []
    AZIMUTH = 0  # Panel orientado al norte (hemisferio sur)

    print("⚙️ Calculando energía para diferentes inclinaciones...")

    for beta in tilts:
        poa = pvlib.irradiance.get_total_irradiance(
            surface_tilt=beta,
            surface_azimuth=AZIMUTH,
            solar_zenith=solpos['zenith'],
            solar_azimuth=solpos['azimuth'],
            dni=df['DNI'],
            ghi=df['GHI'],
            dhi=df['DHI'],
            model='perez'
        )
        energies.append(poa['poa_global'].sum())

    # Determinar inclinación óptima
    beta_opt = tilts[np.argmax(energies)]
    print(f"\n✅ Inclinación óptima anual para Puno (modelo Pérez): {beta_opt:.1f}°")

    # Mostrar gráfico
    plt.figure(figsize=(8, 5))
    plt.plot(tilts, energies, linewidth=2, label="Energía anual simulada")
    plt.axvline(beta_opt, color='r', linestyle='--', label=f'Óptimo = {beta_opt:.1f}°')
    plt.xlabel("Inclinación del panel (°)")
    plt.ylabel("Energía anual acumulada (Wh/m²)")
    plt.title("Inclinación óptima anual - Puno 2024 (NASA POWER + pvlib)")
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()