import random
import time

numero = random.randint(1,10)
intentos = 3
puntos = 0
#bucle principal
while True:
    time.sleep = 3
    print(numero)
    elige_numero = int(input("elige un numero del 1 al 10"))
    if elige_numero == numero:
        intentos -= 1
        puntos += 1
        print("ese numero es correcto, ganaste un punto")
        print("provemos con otro numero, a ver si ganas mas puntos")
        numero = random.randint(1,10)
    elif intentos == 0:
        if puntos == 0:
            print("no adivinaste, el numero era", numero, "se acabo el juego")
        else:
            print("ganaste, con", puntos, "puntos")
    else:
        intentos -= 1
        print("te quedan", intentos,"intentos")