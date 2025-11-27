
import numpy as np
from math import *
from typing import Callable

"""
===============================================
 GUÍA DE USO – CÓMO INGRESAR FUNCIONES Y DATOS
===============================================

⚠️ IMPORTANTE:
Todas las funciones f(x), g(x), f'(x) que ingreses se evalúan con `eval()`.
Esto significa que puedes usar:
    - Operaciones normales: +, -, *, /, **
    - Funciones matemáticas: sin(x), cos(x), exp(x), log(x), sqrt(x), etc.
    - La variable SIEMPRE debe llamarse: x

===============================================
1) MÉTODO DE BISECCIÓN
-----------------------------------------------
Ejemplo de entrada:
    f(x): x**3 - 5*x + 1
    a: 0
    b: 1

Requisitos:
    - f(a) y f(b) deben tener signos opuestos.

===============================================
2) MÉTODO DE PUNTO FIJO
-----------------------------------------------
Ejemplo de entrada:
    g(x): (x**3 + 1)/5
    x0: 0.5

Requisitos:
    - Debe cumplirse |g’(x)| < 1 cerca de la raíz para converger.

===============================================
3) MÉTODO DE NEWTON-RAPHSON
-----------------------------------------------
Ejemplo de entrada:
    f(x): x**3 - x - 2
    f'(x): 3*x**2 - 1
    x0: 1

===============================================
4) MÉTODO DE LA SECANTE
-----------------------------------------------
Ejemplo:
    f(x): x*cos(x) - 1
    x0: 0
    x1: 1

===============================================
5) MÉTODO DE AITKEN (Aceleración de punto fijo)
-----------------------------------------------
Ejemplo:
    g(x): (x**2 + 4)/10
    x0: 1

===============================================
6) MÉTODO DE JACOBI
-----------------------------------------------
Para resolver A x = b

Ejemplo:
Matriz A (3x3):
    4  1  0
    1  3 -1
    0 -1  2

Vector b:
    15 10 10

===============================================
7) MÉTODO DE GAUSS-SEIDEL
-----------------------------------------------
Igual que Jacobi, pero más rápido.

===============================================
CRITERIOS DE PARADA:
-----------------------------------------------
1) tol = parar por tolerancia
2) iters = parar por iteraciones
3) both = detener cuando se cumpla cualquiera
4) all = realiza todas las iteraciones sin parar

===============================================
EJEMPLOS DE FUNCIONES VÁLIDAS:
-----------------------------------------------
f(x) = x**2 - 4
f(x) = sin(x) - x/2
f(x) = exp(x) - 3*x

===============================================
"""

Ejemplo de entrada:
    f(x): x**3 - 5*x + 1
    a: 0
    b: 1

Requisitos:
    - f(a) y f(b) deben tener signos opuestos.

def biseccion(
    f, a, b,
    tol=1e-6,
    max_iter=100,
    stop_by="tol"
):
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError("f(a) y f(b) deben tener signos opuestos.")

    for k in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        err = abs(b - a) / 2
        conv_tol = (abs(fc) < tol) or (err < tol)

        # 4) Ejecutar todas las iteraciones
        if stop_by == "all":
            if k >= max_iter:
                return c, k, True

        if stop_by == "tol" and conv_tol:
            return c, k, True
        if stop_by == "iters" and k >= max_iter:
            return c, k, True
        if stop_by == "both" and (conv_tol or k >= max_iter):
            return c, k, True

        if fa * fc < 0:
            b, fb = c, fc
        else:
            a, fa = c, fc

    return c, max_iter, False


def punto_fijo(
    g, x0,
    tol=1e-6,
    max_iter=100,
    stop_by="tol"
):
    x = float(x0)

    for k in range(1, max_iter + 1):
        x_new = g(x)
        err = abs(x_new - x)
        conv_tol = err < tol

        if stop_by == "all":
            if k >= max_iter:
                return x_new, k, True

        if stop_by == "tol" and conv_tol:
            return x_new, k, True
        if stop_by == "iters" and k >= max_iter:
            return x_new, k, True
        if stop_by == "both" and (conv_tol or k >= max_iter):
            return x_new, k, True

        x = x_new

    return x, max_iter, False


def newton_raphson(
    f, df, x0,
    tol=1e-6,
    max_iter=100,
    stop_by="tol"
):
    x = float(x0)

    for k in range(1, max_iter + 1):
        dfx = df(x)
        if dfx == 0:
            return x, k - 1, False

        x_new = x - f(x) / dfx
        err = abs(x_new - x)
        conv_tol = err < tol

        if stop_by == "all":
            if k >= max_iter:
                return x_new, k, True

        if stop_by == "tol" and conv_tol:
            return x_new, k, True
        if stop_by == "iters" and k >= max_iter:
            return x_new, k, True
        if stop_by == "both" and (conv_tol or k >= max_iter):
            return x_new, k, True

        x = x_new

    return x, max_iter, False


def secante(
    f, x0, x1,
    tol=1e-6,
    max_iter=100,
    stop_by="tol"
):
    x_prev = float(x0)
    x = float(x1)

    for k in range(1, max_iter + 1):
        fx = f(x)
        fx_prev = f(x_prev)
        denom = fx - fx_prev

        if denom == 0:
            return x, k - 1, False

        x_new = x - fx * (x - x_prev) / denom
        err = abs(x_new - x)
        conv_tol = err < tol

        if stop_by == "all":
            if k >= max_iter:
                return x_new, k, True

        if stop_by == "tol" and conv_tol:
            return x_new, k, True
        if stop_by == "iters" and k >= max_iter:
            return x_new, k, True
        if stop_by == "both" and (conv_tol or k >= max_iter):
            return x_new, k, True

        x_prev, x = x, x_new

    return x, max_iter, False


def aitken(
    g, x0,
    tol=1e-6,
    max_iter=100,
    stop_by="tol"
):
    x0 = float(x0)
    x1 = g(x0)
    x2 = g(x1)

    for k in range(1, max_iter + 1):
        denom = x2 - 2 * x1 + x0
        if denom == 0:
            return x2, k - 1, False

        x_acc = x0 - (x1 - x0) ** 2 / denom
        err = abs(x_acc - x2)
        conv_tol = err < tol

        if stop_by == "all":
            if k >= max_iter:
                return x_acc, k, True

        if stop_by == "tol" and conv_tol:
            return x_acc, k, True
        if stop_by == "iters" and k >= max_iter:
            return x_acc, k, True
        if stop_by == "both" and (conv_tol or k >= max_iter):
            return x_acc, k, True

        x0, x1, x2 = x1, x2, g(x2)

    return x_acc, max_iter, False


def jacobi(
    A, b,
    x0=None,
    tol=1e-6,
    max_iter=100,
    stop_by="tol"
):
    A = np.array(A, float)
    b = np.array(b, float)
    n = A.shape[0]
    x = np.zeros(n) if x0 is None else np.array(x0, float)

    D = np.diag(np.diag(A))
    R = A - D
    D_inv = np.diag(1 / np.diag(D))

    for k in range(1, max_iter + 1):
        x_new = D_inv @ (b - R @ x)
        conv_tol = np.linalg.norm(x_new - x, np.inf) < tol

        if stop_by == "all":
            if k >= max_iter:
                return x_new, k, True

        if stop_by == "tol" and conv_tol:
            return x_new, k, True
        if stop_by == "iters" and k >= max_iter:
            return x_new, k, True
        if stop_by == "both" and (conv_tol or k >= max_iter):
            return x_new, k, True

        x = x_new

    return x, max_iter, False


def gauss_seidel(
    A, b,
    x0=None,
    tol=1e-6,
    max_iter=100,
    stop_by="tol"
):
    A = np.array(A, float)
    b = np.array(b, float)
    n = len(A)
    x = np.zeros(n) if x0 is None else np.array(x0, float)

    for k in range(1, max_iter + 1):
        x_old = x.copy()
        for i in range(n):
            s1 = np.dot(A[i, :i], x[:i])
            s2 = np.dot(A[i, i+1:], x_old[i+1:])
            x[i] = (b[i] - s1 - s2) / A[i, i]

        conv_tol = np.linalg.norm(x - x_old, np.inf) < tol

        if stop_by == "all":
            if k >= max_iter:
                return x, k, True

        if stop_by == "tol" and conv_tol:
            return x, k, True
        if stop_by == "iters" and k >= max_iter:
            return x, k, True
        if stop_by == "both" and (conv_tol or k >= max_iter):
            return x, k, True

    return x, max_iter, False


# ================================
#   UTILIDADES
# ================================

def pedir_criterio_parada(nombre):
    print(f"\nCriterio de parada para {nombre}:")
    print("1) Por tolerancia")
    print("2) Por número de iteraciones")
    print("3) Lo que ocurra primero")
    print("4) Ejecutar todas las iteraciones (ignorar tolerancia)")

    opcion = int(input("Elige (1-4): "))

    if opcion == 1:
        stop_by = "tol"
    elif opcion == 2:
        stop_by = "iters"
    elif opcion == 3:
        stop_by = "both"
    elif opcion == 4:
        stop_by = "all"
    else:
        raise ValueError("Opción inválida.")

    if stop_by in ("tol", "both"):
        tol = float(input("Tolerancia: "))
    else:
        tol = 1e-6

    if stop_by in ("iters", "both", "all"):
        max_iter = int(input("Máximo de iteraciones: "))
    else:
        max_iter = 100

    return stop_by, tol, max_iter


def preguntar_continuar():
    print("\n¿Deseas continuar?")
    op = input("(s/n): ").strip().lower()
    return op == "s"


# ================================
#   MENÚ PRINCIPAL
# ================================

def main():
    while True:
        print("\n===== MÉTODOS NUMÉRICOS =====")
        print("0. Salir")
        print("1. Bisección")
        print("2. Punto Fijo")
        print("3. Newton-Raphson")
        print("4. Secante")
        print("5. Aitken")
        print("6. Jacobi")
        print("7. Gauss-Seidel")

        metodo = int(input("Selecciona un método (0-7): "))

        if metodo == 0:
            print("\nHasta luego")
            break

        # Métodos que necesitan f(x)
        if metodo in [1, 4]:
            expr = input("Ingresa la función f(x): ")
            f = lambda x: eval(expr)

        if metodo == 1:
            a = float(input("a = "))
            b = float(input("b = "))
            stop_by, tol, max_iter = pedir_criterio_parada("Bisección")
            raiz, it, ok = biseccion(f, a, b, tol, max_iter, stop_by)
            print(f"\nRaíz ≈ {raiz}\nIteraciones: {it}\nConvergió: {ok}")

        elif metodo == 2:
            g_expr = input("Ingresa g(x): ")
            g = lambda x: eval(g_expr)
            x0 = float(input("x0 = "))
            stop_by, tol, max_iter = pedir_criterio_parada("Punto fijo")
            raiz, it, ok = punto_fijo(g, x0, tol, max_iter, stop_by)
            print(f"\nRaíz ≈ {raiz}\nIteraciones: {it}\nConvergió: {ok}")

        elif metodo == 3:
            expr = input("Ingresa f(x): ")
            d_expr = input("Ingresa f'(x): ")
            f = lambda x: eval(expr)
            df = lambda x: eval(d_expr)
            x0 = float(input("x0 = "))
            stop_by, tol, max_iter = pedir_criterio_parada("Newton-Raphson")
            raiz, it, ok = newton_raphson(f, df, x0, tol, max_iter, stop_by)
            print(f"\nRaíz ≈ {raiz}\nIteraciones: {it}\nConvergió: {ok}")

        elif metodo == 4:
            x0 = float(input("x0 = "))
            x1 = float(input("x1 = "))
            stop_by, tol, max_iter = pedir_criterio_parada("Secante")
            raiz, it, ok = secante(f, x0, x1, tol, max_iter, stop_by)
            print(f"\nRaíz ≈ {raiz}\nIteraciones: {it}\nConvergió: {ok}")

        elif metodo == 5:
            g_expr = input("g(x): ")
            g = lambda x: eval(g_expr)
            x0 = float(input("x0 = "))
            stop_by, tol, max_iter = pedir_criterio_parada("Aitken")
            raiz, it, ok = aitken(g, x0, tol, max_iter, stop_by)
            print(f"\nRaíz ≈ {raiz}\nIteraciones: {it}\nConvergió: {ok}")

        elif metodo == 6:
            n = int(input("Tamaño de A: "))
            A = np.zeros((n, n))
            print("Ingresa A:")
            for i in range(n):
                A[i] = list(map(float, input().split()))

            b = np.array(list(map(float, input("Vector b: ").split())))
            stop_by, tol, max_iter = pedir_criterio_parada("Jacobi")

            x, it, ok = jacobi(A, b, None, tol, max_iter, stop_by)
            print(f"\nSolución ≈ {x}\nIteraciones: {it}\nConvergió: {ok}")

        elif metodo == 7:
            n = int(input("Tamaño de A: "))
            A = np.zeros((n, n))
            print("Ingresa A:")
            for i in range(n):
                A[i] = list(map(float, input().split()))

            b = np.array(list(map(float, input("Vector b: ").split())))
            stop_by, tol, max_iter = pedir_criterio_parada("Gauss-Seidel")

            x, it, ok = gauss_seidel(A, b, None, tol, max_iter, stop_by)
            print(f"\nSolución ≈ {x}\nIteraciones: {it}\nConvergió: {ok}")

        # PREGUNTA SI DESEA CONTINUAR
        if not preguntar_continuar():
            print("\nHasta luego")
            break


if __name__ == "__main__":
    main()
