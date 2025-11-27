# 📘 **README -- Métodos Numéricos en Python**

Este proyecto implementa los principales **métodos numéricos para
encontrar raíces y resolver sistemas lineales** desde un menú totalmente
interactivo.\
Incluye:

-   ✔ Bisección\
-   ✔ Punto Fijo\
-   ✔ Newton--Raphson\
-   ✔ Secante\
-   ✔ Aitken (aceleración Δ²)\
-   ✔ Jacobi\
-   ✔ Gauss--Seidel

El programa está diseñado para uso universitario, laboratorios,
prácticas y clases de Métodos Numéricos.

------------------------------------------------------------------------

# 🚀 **Características principales**

-   Menú interactivo\
-   Control total sobre tolerancias\
-   Control de iteraciones máximas\
-   Elección del criterio de parada\
-   Validación de intervalos para bisección\
-   Métodos para ecuaciones no lineales y sistemas lineales\
-   Uso sencillo y estructurado

------------------------------------------------------------------------

# 🧩 **Requisitos**

Este proyecto requiere:

    Python 3.x
    numpy

Instalar dependencias:

``` bash
pip install numpy
```

------------------------------------------------------------------------

# ▶️ **Cómo ejecutar**

Desde consola:

``` bash
python main.py
```

Aparecerá el menú:

    ===== MÉTODOS NUMÉRICOS =====
    0. Salir
    1. Bisección
    2. Punto Fijo
    3. Newton-Raphson
    4. Secante
    5. Aitken
    6. Jacobi
    7. Gauss-Seidel

Selecciona un método (0--7) y sigue las instrucciones.

------------------------------------------------------------------------

# ✍️ **Cómo ingresar funciones**

El programa utiliza `eval()`, por lo cual puedes escribir expresiones
como si estuvieras en Python.

### ✔ Operadores permitidos

    +    -    *    /    **    (potencia)

### ✔ Funciones matemáticas permitidas

    sin(x), cos(x), tan(x)
    exp(x), log(x)
    sqrt(x)
    fabs(x)
    pi, e

### ⚠ Reglas importantes

-   La variable debe llamarse **x**.\
-   No uses funciones inventadas; solo funciones matemáticas reales.\
-   Usa `**` para potencias, NO `^`.

Ejemplos válidos:

    x**3 - 2
    sin(x) - x/3
    exp(x) - 5
    sqrt(x+1) - 3

------------------------------------------------------------------------

# 🎯 **Criterios de parada**

El sistema te permite seleccionar 4 modos de parada:

  Opción   Código      ¿Qué hace?
  -------- ----------- -----------------------------------------------------
  1        `"tol"`     Detiene cuando error \< tolerancia
  2        `"iters"`   Detiene cuando llega al máximo de iteraciones
  3        `"both"`    Se detiene si se cumple cualquiera de las dos
  4        `"all"`     Ejecuta TODAS las iteraciones, ignorando tolerancia

------------------------------------------------------------------------

# 📌 **Ejemplos completos para cada método**

### **1️⃣ Bisección**

Resolver: \[ f(x) = x\^3 - 2 \]

Entrada:

    Ingresa la función f(x): x**3 - 2
    a = 1
    b = 2

------------------------------------------------------------------------

### **2️⃣ Punto Fijo**

\[ g(x) = (x+2)\^{1/3} \]

Entrada:

    g(x): (x+2)**(1/3)
    x0 = 1

------------------------------------------------------------------------

### **3️⃣ Newton--Raphson**

\[ f(x)=x\^3 - x - 1 \] \[ f'(x)=3x\^2 - 1 \]

Entrada:

    Ingresa f(x): x**3 - x - 1
    Ingresa f'(x): 3*x**2 - 1
    x0 = 1

------------------------------------------------------------------------

### **4️⃣ Secante**

\[ f(x)=x`\cos`{=tex}(x) - 1 \]

Entrada:

    f(x): x*cos(x) - 1
    x0 = 0
    x1 = 1

------------------------------------------------------------------------

### **5️⃣ Aitken**

Entrada:

    g(x): (x**2 + 4)/10
    x0 = 1

------------------------------------------------------------------------

### **6️⃣ Jacobi**

Sistema: \[ 4x + y = 15 \] \[ x + 3y - z = 10 \] \[ -y + 2z = 10 \]

Entrada:

    Tamaño de A: 3
    Ingresa A:
    4 1 0
    1 3 -1
    0 -1 2

    Vector b: 15 10 10

------------------------------------------------------------------------

### **7️⃣ Gauss--Seidel**

Mismo sistema que Jacobi:

    Tamaño de A: 3
    Ingresa A:
    4 1 0
    1 3 -1
    0 -1 2

    Vector b: 15 10 10

------------------------------------------------------------------------

# 💡 Notas importantes

### Métodos de raíces

  Método            Observación
  ----------------- -----------------------------------------
  Bisección         Siempre converge si hay cambio de signo
  Punto fijo        Puede divergir si g'(x) ≥ 1
  Newton--Raphson   Rápido, pero no funciona si f'(x)=0
  Secante           No necesita derivada
  Aitken            Acelera convergencia de punto fijo

### Sistemas lineales

  Método          Recomendación
  --------------- -------------------------------------
  Jacobi          Converge si A es diagonal dominante
  Gauss--Seidel   Más rápido que Jacobi

------------------------------------------------------------------------

# 📁 **Estructura sugerida del proyecto**

    📂 metodos_numericos
    │── main.py        # Contiene el menú principal
    │── README.md      # Este documento

------------------------------------------------------------------------

# 🙌 **Autor**

Proyecto realizado por **Tu Nombre**, como herramienta académica para el
estudio de métodos numéricos.
