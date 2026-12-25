# Resolución numérica de una EDP parabólica mediante diferencias finitas

## Descripción

Este proyecto estudia la resolución numérica de una ecuación en derivadas parciales parabólica mediante el método de diferencias finitas.

Se analiza la ecuación:

$$
u_t=u_{xx}-u_x+u,\qquad 0<x<1,\quad t>0
$$

sujeta a una condición de contorno de Neumann en \(x=0\), una condición de Dirichlet en \(x=1\) y una condición inicial:

$$
u_x(0,t)=2t,\qquad u(1,t)=\frac{t^2}{2}
$$

$$
u(x,0)=\sin(x)+\cos(x)
$$

El estudio desarrolla y compara tres esquemas numéricos: explícito, implícito y Crank-Nicolson. Se presenta su formulación mediante diferencias finitas, el tratamiento de las condiciones de contorno y la aproximación de la solución en un instante de tiempo determinado.

## Métodos numéricos estudiados

### 1. Esquema explícito

Se construye un esquema explícito utilizando aproximaciones por diferencias finitas para las derivadas temporales y espaciales.

El procedimiento permite calcular los valores de la solución en un nuevo nivel temporal a partir de los valores conocidos en el nivel anterior.

### 2. Esquema implícito

Se formula un esquema implícito en el que las derivadas espaciales se evalúan en el nivel temporal siguiente. Esto conduce a un sistema de ecuaciones lineales que debe resolverse en cada paso temporal.

### 3. Esquema de Crank-Nicolson

Se desarrolla el esquema de Crank-Nicolson, que combina la información de los niveles temporales actual y siguiente mediante un promedio del operador espacial discreto.

Se presenta su formulación matricial y el tratamiento de las condiciones de contorno dentro del sistema.

## Parámetros de discretización

Se utilizan los siguientes parámetros:

| Parámetro | Valor |
|---|---:|
| Dominio espacial | [0, 1] |
| Paso espacial (h) | 0.1 |
| Paso temporal (k) | 0.0005 |
| Tiempo final (T) | 1 |
| Pasos temporales | 2000 |

## Visualización de resultados

Se incorpora un script en Python para generar una tabla de valores y representar gráficamente la solución aproximada en el instante \(T=1\).

El script utiliza:

- NumPy para generar la malla espacial y realizar operaciones numéricas.
- Pandas para organizar los valores en una tabla.
- Matplotlib para representar gráficamente la solución.

**Nota:** el vector de solución incluido inicialmente en el script es ilustrativo. Debe sustituirse por los valores calculados mediante el esquema numérico correspondiente para representar los resultados efectivos del método.

## Tecnologías utilizadas

- Python 3.
- NumPy.
- Pandas.
- Matplotlib.
- Métodos de diferencias finitas.
- Álgebra lineal numérica.

## Estructura del proyecto

```text
edp-parabolica-diferencias-finitas/
├── README.md
├── LICENSE
├── src/
│   └── visualizacion_solucion_edp.py
└── docs/
    └── informe_edp_parabolica.docx
```

## Instalación y ejecución

Instalar las dependencias:

```bash
pip install numpy pandas matplotlib
```

Ejecutar el script:

```bash
python src/visualizacion_solucion_edp.py
```

## Autor

Leonel Antonio Prudencio Castro

## Licencia

Este proyecto se distribuye bajo la licencia MIT para los componentes de código propios que se encuentren cubiertos por ella.
