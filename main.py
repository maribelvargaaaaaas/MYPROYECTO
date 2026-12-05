
from paquete_finanzas.calculos import obtener_fecha, verificar_saldo
from paquete_finanzas.archivos import guardar_movimiento, leer_movimientos

# Creamos el archivo vacío por primera vez si no existe usando with open
with open("movimientos.txt", "a") as archivo:
    archivo.write("")

# 2. Cuerpo principal del programa
saldo = 0

print("¡Bienvenido a tu Gestor de Gastos e Ingresos!")

while True:
    print(f"\n--- MENÚ PRINCIPAL (Saldo actual: ${saldo}) ---")
    print("1. Registrar un Ingreso")
    print("2. Registrar un Gasto")
    print("3. Ver historial guardado")
    print("4. Salir")
    
    opcion = input("Elegí una opción (1-4): ")
    
    if opcion == "1":
        detalle = input("Descripción del ingreso: ")
        monto = float(input("Monto ($): "))
        fecha = obtener_fecha()
        
        saldo = saldo + monto
        
        linea = f"{fecha} - Ingreso: {detalle} - ${monto}"
        guardar_movimiento(linea)
        print("Ingreso guardado correctamente.")
        print(verificar_saldo(saldo))
        
    elif opcion == "2":
        detalle = input("Descripción del gasto: ")
        monto = float(input("Monto ($): "))
        fecha = obtener_fecha()
        
        saldo = saldo - monto
        
        linea = f"{fecha} - Gasto: {detalle} - -${monto}"
        guardar_movimiento(linea)
        print("Gasto guardado correctamente.")
        print(verificar_saldo(saldo))
        
    elif opcion == "3":
        leer_movimientos()
        
    elif opcion == "4":
        print("¡Hasta luego! Tus datos quedaron guardados en movimientos.txt.")
        break
        
    else:
        print("Opción incorrecta. Elegí un número del 1 al 4.")