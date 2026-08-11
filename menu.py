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

    if opcion == 1:
        while True:
            jugador_nuevo = Jugador()
            jugador_nuevo.asignar_nombre()
            print("Bienvenido a tu nuevo hogar viajero, este es el mapa de tu nueva aventura.")
            mapita = Mapa()
            mapita.mapa_novato()

            entrada_praderas = input("Entrar a las praderas (si/no): ").lower()

            if entrada_praderas != "si" or entrada_praderas != "no":
                print("opción incorrecta. Escriba 'Si' o 'No' para "¿)

            elif entrada_praderas = "si":
                






            


