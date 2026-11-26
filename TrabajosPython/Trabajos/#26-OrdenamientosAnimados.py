# #26-OrdenamientosAnimados.py
# Descripción del programa: Pide el método de ordenamiento y después la cantidad de
# elementos. Genera un arreglo aleatorio entre 1 y 15 y lo ordena mostrando la gráfica
# de barras verticales en cada paso, redibujándola siempre en el mismo lugar.
# Autor/es: Ángel Adrián Barragán Ruiz
# Fecha: 2026-11-25

import random
import time

SIMBOLO = "█"
ANCHO = 3
RETARDO = 0.1

# -----Funciones-----

def GenerarArreglo(n: int) -> list:
    """
    Genera un arreglo de n números enteros aleatorios entre 1 y 15.

    Parameters:
        n (int): Cantidad de elementos del arreglo, entre 10 y 30.

    Returns:
        list: Lista de n enteros entre 1 y 15.

    Examples:
        >>> len(GenerarArreglo(10))
        10
    """
    return [random.randint(1, 15) for _ in range(n)]


def DibujarBarras(arreglo: list, titulo: str) -> str:
    """
    Construye la gráfica de barras verticales del arreglo, con los valores debajo de cada barra.

    Parameters:
        arreglo (list): Lista de enteros positivos a graficar.
        titulo (str): Texto que aparece en la primera línea de la gráfica.

    Returns:
        str: Gráfica lista para imprimirse.

    Examples:
        >>> print(DibujarBarras([1, 3], "Prueba"))
        Prueba
          █
          █   █
          █   █
          1   3
        <BLANKLINE>
    """
    altura = max(arreglo)
    lineas = [titulo]
    for nivel in range(altura, 0, -1):
        fila = ""
        for valor in arreglo:
            simbolo = SIMBOLO if valor >= nivel else " "
            fila += f"{simbolo:^{ANCHO}}"
        lineas.append(fila.rstrip())
    etiquetas = "".join(f"{valor:^{ANCHO}}" for valor in arreglo)
    lineas.append(etiquetas)
    return "\n".join(lineas) + "\n"


def MostrarFrame(arreglo: list, nombre: str) -> None:
    """
    Dibuja un cuadro de la animación en el mismo lugar de la consola, sobrescribiendo el anterior.

    Parameters:
        arreglo (list): Estado actual del arreglo.
        nombre (str): Nombre del método de ordenamiento.

    Returns:
        None
    """
    # \033[H regresa el cursor al inicio; \033[J borra lo que haya quedado abajo
    print("\033[H" + DibujarBarras(arreglo, f"Ordenamiento por {nombre}") + "\033[J", end="", flush=True)


def MostrarOrdenamiento(arreglo: list, pasos, nombre: str) -> None:
    """
    Recorre los pasos de un ordenamiento y dibuja cada uno en el mismo lugar.

    Parameters:
        arreglo (list): Lista que se está ordenando.
        pasos (generator): Generador devuelto por alguno de los métodos de ordenamiento.
        nombre (str): Nombre del método, para mostrarlo en el título.

    Returns:
        None
    """
    print("\033[2J", end="")  # limpia la pantalla una sola vez al empezar
    MostrarFrame(arreglo, nombre)
    for estado in pasos:
        time.sleep(RETARDO)
        MostrarFrame(estado, nombre)
    time.sleep(RETARDO)
    MostrarFrame(arreglo, nombre)


def BurbujaPasos(arreglo: list):
    """
    Ordena el arreglo con el método de burbuja y cede el estado después de cada intercambio.

    Parameters:
        arreglo (list): Lista a ordenar (se modifica en su lugar).

    Yields:
        list: El mismo arreglo en su estado actual.
    """
    n = len(arreglo)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if arreglo[j] > arreglo[j + 1]:
                arreglo[j], arreglo[j + 1] = arreglo[j + 1], arreglo[j]
                yield arreglo


def InsercionPasos(arreglo: list):
    """
    Ordena el arreglo con el método de inserción y cede el estado en cada movimiento.

    Parameters:
        arreglo (list): Lista a ordenar (se modifica en su lugar).

    Yields:
        list: El mismo arreglo en su estado actual.
    """
    for i in range(1, len(arreglo)):
        actual = arreglo[i]
        j = i - 1
        while j >= 0 and arreglo[j] > actual:
            arreglo[j + 1] = arreglo[j]
            j -= 1
            yield arreglo
        arreglo[j + 1] = actual
        yield arreglo


def SeleccionPasos(arreglo: list):
    """
    Ordena el arreglo con el método de selección y cede el estado cada vez que se intercambia.

    Parameters:
        arreglo (list): Lista a ordenar (se modifica en su lugar).

    Yields:
        list: El mismo arreglo en su estado actual.
    """
    n = len(arreglo)
    for i in range(n - 1):
        minimo = i
        for j in range(i + 1, n):
            if arreglo[j] < arreglo[minimo]:
                minimo = j
        if minimo != i:
            arreglo[i], arreglo[minimo] = arreglo[minimo], arreglo[i]
            yield arreglo


def QuicksortPasos(arreglo: list, inicio: int = 0, fin: int = None):
    """
    Ordena el arreglo con Quicksort (partición de Lomuto) y cede el estado en cada intercambio.

    Parameters:
        arreglo (list): Lista a ordenar (se modifica en su lugar).
        inicio (int): Índice inicial de la sublista a ordenar.
        fin (int, opcional): Índice final de la sublista. Por defecto el último elemento.

    Yields:
        list: El mismo arreglo en su estado actual.
    """
    if fin is None:
        fin = len(arreglo) - 1
    if inicio < fin:
        pivote = arreglo[fin]
        i = inicio - 1
        for j in range(inicio, fin):
            if arreglo[j] <= pivote:
                i += 1
                arreglo[i], arreglo[j] = arreglo[j], arreglo[i]
                yield arreglo
        arreglo[i + 1], arreglo[fin] = arreglo[fin], arreglo[i + 1]
        yield arreglo
        p = i + 1
        yield from QuicksortPasos(arreglo, inicio, p - 1)
        yield from QuicksortPasos(arreglo, p + 1, fin)


def PedirMetodo() -> int:
    """
    Muestra el menú de métodos de ordenamiento y valida la opción elegida.

    Returns:
        int: Opción elegida, entre 1 y 4.
    """
    print("Métodos de ordenamiento:")
    print("0. Salir del programa")
    print("1. Burbuja")
    print("2. Inserción")
    print("3. Selección")
    print("4. Quicksort")
    while True:
        try:
            metodo = int(input("Elige un método (0-4): "))
            if metodo == 0:
                exit()
            while metodo < 1 or metodo > 4:
                metodo = int(input("ERROR: Elige un método entre 1 y 4: "))
            return metodo
        except ValueError:
            print("ERROR: Ingresa solo números enteros.")


def PedirN() -> int:
    """
    Solicita al usuario la cantidad de elementos, validando que esté entre 10 y 30.

    Returns:
        int: Número de elementos elegido por el usuario.
    """
    while True:
        try:
            n = int(input("Ingresa la cantidad de elementos (entre 10 y 30): "))
            while n < 10 or n > 30:
                n = int(input("ERROR: Ingresa un valor entre 10 y 30: "))
            return n
        except ValueError:
            print("ERROR: Ingresa solo números enteros.")


# -----Programa principal-----

while True:
    metodo = PedirMetodo()
    n = PedirN()
    arreglo = GenerarArreglo(n)

    if metodo == 1:
        MostrarOrdenamiento(arreglo, BurbujaPasos(arreglo), "Burbuja")
    elif metodo == 2:
        MostrarOrdenamiento(arreglo, InsercionPasos(arreglo), "Inserción")
    elif metodo == 3:
        MostrarOrdenamiento(arreglo, SeleccionPasos(arreglo), "Selección")
    else:
        MostrarOrdenamiento(arreglo, QuicksortPasos(arreglo), "Quicksort")