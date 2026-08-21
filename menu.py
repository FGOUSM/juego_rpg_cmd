from Jugador import Jugador
from mapa import Mapa

#Aquí es donde iniciamos el juego completamente.


while True:
    print("JUEGUITO RANDOM RPG.\n\n")
    print("Seleccione una opción numerica.\n\n")
    print("1. Iniciar Nuevo Juego.")
    print("2. Continuar juego.")
    print("3. Salir del juego")
    opcion = int(input("opcion: "))

    #Si no tiene una partida guardada, le generamos una

    if opcion == 1:
        jugador_nuevo = Jugador()
        jugador_nuevo.asignar_nombre()
        print("\n\nBienvenido a tu nuevo hogar viajero, este es el mapa de tu nueva aventura.")
        mapita = Mapa()
        mapita.mapa_novato()

        while True:

            print("Opciones:\n")
            print("1. Entrar a Praderas\n")
            print("2. Guardar juego")
            print("3. Salir")

            opcion = input("opcion: ").lower()

            if opcion == "1":
                print("opcion incorrecta. Escriba 'Si' o 'No' para ")

            elif opcion == "2":
                jugador_nuevo.guardadoJugador()

            elif opcion == "3":
                print("Gracias por jugar, hasta la proxima!")
                break
                                    






            


