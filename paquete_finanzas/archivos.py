def guardar_movimiento(texto_movimiento):
    with open("movimientos.txt", "a") as archivo:
        archivo.write(texto_movimiento + "\n")


def leer_movimientos():
    print("--- HISTORIAL DE MOVIMIENTOS ---")
    with open("movimientos.txt", "r") as archivo:
        print(archivo.read())