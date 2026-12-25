"""
Visualización de una solución numérica de una EDP parabólica.

Este script reproduce el código incluido en el anexo del informe
"Actividad: Ecuaciones en derivadas parciales".

IMPORTANTE:
El vector u_T se define inicialmente como un ejemplo ilustrativo
u_T = sin(x) + cos(x), tal como aparece en el documento. Para graficar
los resultados calculados con Crank-Nicolson, sustituya ese vector por
la solución numérica obtenida mediante el método.
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


def main():
    # Parámetros de discretización
    h = 0.1
    k = 0.0005

    # Malla espacial
    x = np.arange(0, 1 + h, h)

    # Ejemplo ilustrativo de solución en T = 1.
    # Sustituir por el vector obtenido al resolver la EDP con Crank-Nicolson.
    u_T = np.sin(x) + np.cos(x)

    # Tabla de valores
    tabla = pd.DataFrame({
        "x": x,
        "u(x,1)": u_T
    })

    print("Aproximación de la solución en T = 1")
    print(tabla.to_string(index=False))

    # Gráfica de la solución
    plt.figure()
    plt.plot(x, u_T, marker="o")
    plt.xlabel("x")
    plt.ylabel("u(x,1)")
    plt.title("Solución numérica aproximada en T = 1")
    plt.grid(True)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
