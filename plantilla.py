# Nombre y apellido: Tiago Nanni
# PLANTILLA PARCIAL: copiar a parcial.py y completar (los pass son lo que falta)
import csv
import random
from datetime import datetime

CAMPOS = []          # encabezado del CSV que se guarda


def cargar_datos(ruta):
    """Lee un CSV y devuelve lista/dict. try/except FileNotFoundError."""
    datos = []
    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            lector = csv.reader(archivo)
            next(lector)                       # saltear encabezado
            for fila in lector:
                pass                           # armar dict y convertir con int()/float()
    except FileNotFoundError:
        print(f"No se encontró el archivo {ruta}")
    return datos


def procesar_uno(datos, item, vistos):
    """Cadena de reglas EN ORDEN de prioridad. Devuelve la traza."""
    if item["id"] in vistos:
        resultado = "duplicado"
    else:
        resultado = "aplicado"                 # solo acá se modifica
    vistos.add(item["id"])                     # AL FINAL
    return {"id": item["id"], "resultado": resultado}


def procesar_todos(datos, items):
    vistos = set()                             # se crea UNA vez
    trazas = []
    for item in items:
        trazas.append(procesar_uno(datos, item, vistos))
    return trazas


def contar_resultados(trazas):
    cantidades = {}
    for traza in trazas:
        r = traza["resultado"]
        cantidades[r] = cantidades.get(r, 0) + 1
    return cantidades


def guardar_csv(filas, campos, ruta):          # "w" reemplaza
    with open(ruta, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(campos)
        for fila in filas:
            escritor.writerow([fila[c] for c in campos])


def registrar_log(trazas, ruta):               # "a" agrega al final
    ahora = datetime.now().strftime("%d/%m/%Y %H:%M")
    with open(ruta, "a", encoding="utf-8") as archivo:
        for t in trazas:
            archivo.write(f"{ahora} | {t['id']} | {t['resultado']}\n")


def mostrar_menu():
    print("\n=== MENÚ ===")
    print("1. Ver datos")
    print("2. Consultar por ID")
    print("3. Procesar")
    print("4. Ver resumen")
    print("5. Guardar archivos")
    print("0. Salir")


def ejecutar_opcion(opcion, datos, valor=""):
    """Devuelve el texto a mostrar (sin input ni print)."""
    if opcion == "1":
        return "..."
    elif opcion == "0":
        return "¡Hasta luego!"
    else:
        return "Opción inválida"


def main():
    datos = {"items": cargar_datos("datos.csv"), "trazas": None}
    while True:
        mostrar_menu()
        opcion = input("Elegí una opción: ").strip()
        valor = ""
        if opcion == "2":
            valor = input("ID: ").strip()
        print(ejecutar_opcion(opcion, datos, valor))
        if opcion == "0":
            break


main()
