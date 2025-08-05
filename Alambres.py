import numpy as np
import matplotlib.pyplot as plt
import matplotlib.lines as mlines

# Constantes
mu_0 = 4 * np.pi * 1e-7
I = 2.0  # Corriente aumentada a 2A

# Configuración 3 alambres separados 2 metros en eje X
config_3 = [(-2, 0, -1), (0, 0, 1), (2, 0, -1)]

# Configuración 5 alambres en cruz
config_5 = [(-2, 0, -1), (2, 0, -1), (0, 0, 1), (0, -2, 1), (0, 2, -1)]

# Grilla más amplia
x = np.linspace(-5, 5, 60)
y = np.linspace(-5, 5, 60)
X, Y = np.meshgrid(x, y)

# Función para calcular el campo
def calcular_B(X, Y, alambres):
    Bx = np.zeros_like(X)
    By = np.zeros_like(Y)
    for (x0, y0, sentido) in alambres:
        dx = X - x0
        dy = Y - y0
        r2 = dx**2 + dy**2
        r2[r2 == 0] = 1e-20  # evitar división por cero
        coef = mu_0 * I / (2 * np.pi * r2)
        Bx += sentido * (-dy) * coef
        By += sentido * dx * coef
    return Bx, By

# Función de graficación
def graficar_campo(X, Y, Bx, By, alambres, titulo):
    magnitud = np.sqrt(Bx**2 + By**2)
    Bx_norm = Bx / magnitud
    By_norm = By / magnitud

    plt.figure(figsize=(7, 7))
    plt.quiver(X, Y, Bx_norm, By_norm, pivot='mid', color='green', scale=40, width=0.003)

    for (x0, y0, sentido) in alambres:
        if sentido > 0:
            plt.plot(x0, y0, 'ro', markersize=10)  # corriente saliente
        else:
            plt.plot(x0, y0, 'rx', markersize=10)  # corriente entrante

    leyenda = [
        mlines.Line2D([], [], color='red', marker='o', linestyle='None', markersize=8, label='Corriente saliente (+z)'),
        mlines.Line2D([], [], color='red', marker='x', linestyle='None', markersize=8, label='Corriente entrante (-z)')
    ]
    plt.legend(handles=leyenda, loc='upper right')
    plt.title(titulo)
    plt.xlabel("x (m)")
    plt.ylabel("y (m)")
    plt.axis('equal')
    plt.grid(True)
    plt.tight_layout()
    plt.show()

# Simulación 3 alambres
Bx3, By3 = calcular_B(X, Y, config_3)
graficar_campo(X, Y, Bx3, By3, config_3, "Campo magnético - 3 alambres (distancia 2m, I=2A)")

# Simulación 5 alambres
Bx5, By5 = calcular_B(X, Y, config_5)
graficar_campo(X, Y, Bx5, By5, config_5, "Campo magnético - 5 alambres en cruz (I=2A)")
