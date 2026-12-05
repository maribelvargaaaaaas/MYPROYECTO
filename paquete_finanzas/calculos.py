from datetime import datetime

import random

def obtener_fecha():
    ahora = datetime.now()
    return str(ahora)

def verificar_saldo(saldo):
    if saldo < 0:
        avisos = [
            "¡Cuidado! Tenés saldo negativo. Frená los gastos innecesarios.",
            "Alerta: Gastaste más de lo que ingresó. Revisá tus cuentas.",
            "Atención: Tu saldo está en rojo. Intentá no hacer nuevas compras."
        ]
        return random.choice(avisos)
    else:
        return "Tu saldo está en positivo. ¡Venís muy bien, felicidades!"

    
