# #27-AgendaEventos.py
# Descripción del programa: Agenda de eventos con un diccionario donde cada fecha
# guarda una lista de eventos (hora, lugar y descripción). La agenda se carga desde
# agenda.json al iniciar y se guarda en el mismo archivo al salir.
# Autor/es: Ángel Adrián Barragán Ruiz
# Fecha: 2026-11-25

import json
import os
from datetime import datetime

ARCHIVO = "agenda.json"

# -----Funciones-----

def CargarAgenda() -> dict:
    """
    Carga la agenda desde el archivo JSON. Si no existe o no se puede leer, regresa una agenda vacía.

    Returns:
        dict: Diccionario con fechas como llave y lista de eventos como valor.
    """
    if not os.path.exists(ARCHIVO):
        return {}
    try:
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except (json.JSONDecodeError, OSError):
        print("ERROR: No se pudo leer agenda.json, la agenda iniciará vacía.")
        return {}


def GuardarAgenda(agenda: dict) -> None:
    """
    Guarda la agenda en el archivo JSON con formato legible.

    Parameters:
        agenda (dict): Diccionario de la agenda a guardar.

    Returns:
        None
    """
    with open(ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(agenda, archivo, ensure_ascii=False, indent=4)


def PedirFecha() -> str:
    """
    Solicita una fecha en formato DD/MM/AAAA y valida que exista.

    Returns:
        str: Fecha válida en formato DD/MM/AAAA.
    """
    while True:
        fecha = input("Ingresa la fecha (DD/MM/AAAA): ").strip()
        try:
            datetime.strptime(fecha, "%d/%m/%Y")
            return fecha
        except ValueError:
            print("ERROR: Ingresa una fecha válida con formato DD/MM/AAAA.")


def PedirHora() -> str:
    """
    Solicita una hora en formato HH:MM (24 horas) y la valida.

    Returns:
        str: Hora válida en formato HH:MM.
    """
    while True:
        hora = input("Ingresa la hora (HH:MM, 24 horas): ").strip()
        try:
            datetime.strptime(hora, "%H:%M")
            return hora
        except ValueError:
            print("ERROR: Ingresa una hora válida con formato HH:MM.")


def PedirTextoObligatorio(mensaje: str) -> str:
    """
    Solicita un texto que no puede quedar vacío.

    Parameters:
        mensaje (str): Texto que se muestra al usuario al pedir el dato.

    Returns:
        str: Texto ingresado, sin espacios al inicio ni al final.
    """
    texto = input(mensaje).strip()
    while len(texto) < 1:
        texto = input("ERROR: Este campo no puede estar vacío. " + mensaje).strip()
    return texto


def PedirOpcion() -> int:
    """
    Solicita una opción del menú y valida que esté entre 1 y 7.

    Returns:
        int: Opción elegida, entre 1 y 7.
    """
    while True:
        try:
            opcion = int(input("Elige una opción: "))
            while opcion < 1 or opcion > 7:
                opcion = int(input("ERROR: Elige una opción entre 1 y 7: "))
            return opcion
        except ValueError:
            print("ERROR: Ingresa solo números enteros.")


def ImprimirEventos(fecha: str, eventos: list) -> None:
    """
    Imprime los eventos de una fecha numerados.

    Parameters:
        fecha (str): Fecha de los eventos.
        eventos (list): Lista de diccionarios con llaves hora, lugar y descripcion.

    Returns:
        None
    """
    print(f"\nEventos del {fecha}:")
    for i, evento in enumerate(eventos):
        print(f"{i+1}. {evento['hora']} | {evento['lugar']} | {evento['descripcion']}")
    print()


def AgregarEvento(agenda: dict) -> None:
    """
    Pide los datos de un evento y lo agrega a la lista de su fecha, ordenada por hora.

    Parameters:
        agenda (dict): Agenda donde se guardará el evento.

    Returns:
        None
    """
    fecha = PedirFecha()
    evento = {
        "hora": PedirHora(),
        "lugar": PedirTextoObligatorio("Ingresa el lugar: "),
        "descripcion": PedirTextoObligatorio("Ingresa la descripción: "),
    }
    agenda.setdefault(fecha, []).append(evento)
    agenda[fecha].sort(key=lambda e: e["hora"])
    print("Evento agregado correctamente.")


def ConsultarFecha(agenda: dict) -> None:
    """
    Muestra los eventos programados para una fecha.

    Parameters:
        agenda (dict): Agenda a consultar.

    Returns:
        None
    """
    fecha = PedirFecha()
    if fecha not in agenda or len(agenda[fecha]) == 0:
        print("No hay eventos programados para esa fecha.")
        return
    ImprimirEventos(fecha, agenda[fecha])


def MostrarAgendaCompleta(agenda: dict) -> None:
    """
    Muestra todas las fechas de la agenda en orden cronológico con sus eventos.

    Parameters:
        agenda (dict): Agenda a mostrar.

    Returns:
        None
    """
    if len(agenda) == 0:
        print("La agenda está vacía.")
        return
    fechas = sorted(agenda, key=lambda f: datetime.strptime(f, "%d/%m/%Y"))
    for fecha in fechas:
        ImprimirEventos(fecha, agenda[fecha])


def EliminarEvento(agenda: dict) -> None:
    """
    Elimina un evento de una fecha. Si la fecha se queda sin eventos, se borra también.

    Parameters:
        agenda (dict): Agenda de donde se eliminará el evento.

    Returns:
        None
    """
    fecha = PedirFecha()
    if fecha not in agenda or len(agenda[fecha]) == 0:
        print("No hay eventos programados para esa fecha.")
        return
    ImprimirEventos(fecha, agenda[fecha])
    numero = int(input("Ingresa el número del evento a eliminar: "))
    while numero < 1 or numero > len(agenda[fecha]):
        numero = int(input("ERROR: Ingresa un número de evento válido: "))
    eliminado = agenda[fecha].pop(numero - 1)
    if len(agenda[fecha]) == 0:
        del agenda[fecha]
    print(f"Evento eliminado: {eliminado['descripcion']}")


def LiberarFecha(agenda: dict) -> None:
    """
    Elimina todos los eventos de una fecha, dejándola libre.

    Parameters:
        agenda (dict): Agenda donde se liberará la fecha.

    Returns:
        None
    """
    fecha = PedirFecha()
    if fecha not in agenda:
        print("Esa fecha ya está libre.")
        return
    del agenda[fecha]
    print(f"La fecha {fecha} quedó libre.")


def VaciarAgenda(agenda: dict) -> None:
    """
    Elimina todas las fechas y eventos de la agenda, previa confirmación.

    Parameters:
        agenda (dict): Agenda a vaciar.

    Returns:
        None
    """
    confirmacion = input("¿Seguro que quieres vaciar toda la agenda? (s/n): ").strip().lower()
    while confirmacion not in ("s", "n"):
        confirmacion = input("ERROR: Responde s o n: ").strip().lower()
    if confirmacion == "s":
        agenda.clear()
        print("Agenda vaciada.")
    else:
        print("Operación cancelada.")


def Menu() -> None:
    """
    Imprime las opciones del menú principal.

    Returns:
        None
    """
    print("\n----- AGENDA DE EVENTOS -----")
    print("1. Salir")
    print("2. Agregar evento")
    print("3. Consultar eventos de una fecha")
    print("4. Mostrar agenda completa")
    print("5. Eliminar evento")
    print("6. Liberar fecha")
    print("7. Vaciar agenda")


# -----Programa principal-----

agenda = CargarAgenda()

while True:
    Menu()
    opcion = PedirOpcion()

    match opcion:
        case 1:
            GuardarAgenda(agenda)
            print("Agenda guardada en agenda.json.")
            break
        case 2:
            AgregarEvento(agenda)
        case 3:
            ConsultarFecha(agenda)
        case 4:
            MostrarAgendaCompleta(agenda)
        case 5:
            EliminarEvento(agenda)
        case 6:
            LiberarFecha(agenda)
        case 7:
            VaciarAgenda(agenda)
