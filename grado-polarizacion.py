import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, TextBox

# 1. Función para calcular el grado de polarización
def calcular_polarizacion(n, N_laminas):
    theta_B = np.arctan(n)
    
    tau_paralela = 1.0
    tau_perpendicular = (np.sin(2 * theta_B))**4
    
    tau_paralela_N = tau_paralela**N_laminas
    tau_perpendicular_N = tau_perpendicular**N_laminas
    
    G = (tau_paralela_N - tau_perpendicular_N) / (tau_paralela_N + tau_perpendicular_N)
    return G

# 2. Configuración inicial
n_inicial = 1.52
N_laminas = np.arange(1, 21)
G_inicial = calcular_polarizacion(n_inicial, N_laminas)

# Función para imprimir la lista de valores en consola
def imprimir_valores(n, N_laminas, G_valores):
    print(f"\n--- Valores teóricos para n = {n:.4f} ---")
    print(f"{'N (Láminas)':<15} | {'G (Grado de polarización)'}")
    print("-" * 45)
    for n_lam, g_val in zip(N_laminas, G_valores):
        print(f"{n_lam:<15} | {g_val:.6f}")
    print("-" * 45)

imprimir_valores(n_inicial, N_laminas, G_inicial)

# 3. Crear la figura y ajustar el espacio inferior para los dos controles
fig, ax = plt.subplots(figsize=(8, 6))
plt.subplots_adjust(bottom=0.3) # Aumentamos el margen inferior

linea, = ax.plot(N_laminas, G_inicial, linestyle='--', color='gray', zorder=1)
puntos = ax.scatter(N_laminas, G_inicial, c=N_laminas, cmap='rainbow_r', 
                    s=80, edgecolor='black', zorder=2, label=f'n = {n_inicial}')

ax.set_xlabel('Número de láminas (N)')
ax.set_ylabel("Grado de polarización (G')")
ax.set_title("Evolución de G'")
ax.set_ylim(0, 1.05)
ax.set_xticks(N_laminas)
ax.grid(True, linestyle=':', alpha=0.7)
ax.legend()

# 4. Crear el Slider (Cursor)
ax_n = plt.axes([0.2, 0.15, 0.65, 0.03]) # Posición del cursor
slider_n = Slider(
    ax=ax_n,
    label='Índice n',
    valmin=1.0, # Rango desde el vacío (1.0)
    valmax=3.0, # Hasta materiales de alto índice (3.0)
    valinit=n_inicial,
    color='pink'
)
slider_n.vline.set_visible(False)

# 5. Crear la Caja de Texto para introducción manual
ax_box = plt.axes([0.45, 0.05, 0.15, 0.05]) # Posición de la caja debajo del cursor
text_box = TextBox(ax_box, 'n exacto: ', initial=f"{n_inicial:.4f}")

# 6. Funciones de actualización sincronizada
def actualizar(val):
    """Se ejecuta al mover el cursor o al cambiar el valor del slider por código"""
    n_actual = slider_n.val
    nuevas_Y = calcular_polarizacion(n_actual, N_laminas)
    
    linea.set_ydata(nuevas_Y)
    puntos.set_offsets(np.c_[N_laminas, nuevas_Y])
    puntos.set_label(f'n = {n_actual:.4f}')
    ax.legend()
    
    # Sincronizar la caja de texto (sin que vuelva a disparar eventos)
    if text_box.text != f"{n_actual:.4f}":
        text_box.set_val(f"{n_actual:.4f}")
        
    imprimir_valores(n_actual, N_laminas, nuevas_Y)
    fig.canvas.draw_idle()

def submit_manual(text):
    """Se ejecuta al escribir un número en la caja y pulsar Enter"""
    try:
        nuevo_n = float(text)
        # Ajustamos los límites del slider si el usuario introduce un número fuera del rango
        if nuevo_n < slider_n.valmin:
            slider_n.ax.set_xlim(nuevo_n, slider_n.valmax)
            slider_n.valmin = nuevo_n
        elif nuevo_n > slider_n.valmax:
            slider_n.ax.set_xlim(slider_n.valmin, nuevo_n)
            slider_n.valmax = nuevo_n
            
        # Cambiar el valor del slider actualiza automáticamente la gráfica llamando a actualizar()
        slider_n.set_val(nuevo_n)
    except ValueError:
        # Si se introducen letras por error, se ignora y se vuelve al valor anterior
        text_box.set_val(f"{slider_n.val:.4f}")

# Conectar los controles con sus funciones
slider_n.on_changed(actualizar)
text_box.on_submit(submit_manual)

plt.show()