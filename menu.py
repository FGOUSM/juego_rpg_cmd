from Jugador import Jugador
from Enemigo import Enemigo
from mapa import Mapa

#Aquí es donde iniciamos el juego completamente.


while True: #
    print("JUEGUITO RANDOM RPG.\n\n")
    print("Seleccione una opción numerica.\n\n")
    print("1. Iniciar Nuevo Juego.")
    print("2. Continuar juego.")
    print("3. Salir del juego")
    opcion = int(input("opcion: "))

    #Se inicia una nueva partida
    if opcion == 1:
        #Creamos un nuevo jugador de clase "Jugador", asignandole el nombre y mostrando el mapa inicial
        jugador_nuevo = Jugador() 
        jugador_nuevo.asignar_nombre()
        print("\n\nBienvenido a tu nuevo hogar viajero, este es el mapa de tu nueva aventura.\n aún tenemos muchas zonas por descubrir,",
                  "pero no botes ganas, empecemos por algo simple")
        mapita = Mapa()
        mapita.mapa_novato()

        while True: #Se muestran las opciones disponibles estando ya en el mapa

            print("Opciones:\n")
            print("1. Entrar a Praderas\n")
            print("2. Guardar juego")
            print("3. Salir")

            opcion = input("opcion: ").lower()

            #Al entrar a praderas se inicia el combate, generando un nuevo enemigo cada vez que el jugador vence al anterior
            if opcion == "1":
                print("Ha aparecido un enemigo!")
                enemigo = Enemigo()
                enemigo.asignacion_por_nivel(jugador_nuevo)

                while True:
                    jugador_nuevo.estadisticasCombate(enemigo)

                    print("1. Atacar")
                    print("2. Usar pociones")
                    print("Retirarse de la batalla")
                    opcion_pelea = input("Ingrese una opción: ").lower()

                    if opcion == "1": #Atacamos al enemigo, y generamos uno nuevo en caso de que muera. También recuperamos recompensas al vencerlo
                        daño_al_enemigo = jugador_nuevo.ataque(enemigo)
                        enemigo.vida -= daño_al_enemigo
                        if enemigo.vida <= 0: #Se genera un nuevo enemigo al vencer al anterior
                            '''osvaldo, antes de que suceda esto, recupera las recompensas para el jugador (dinero y experiencia)'''

                            enemigo.asignacion_por_nivel(jugador_nuevo)
                    if opcion == "2": 
                        '''osvaldo, desarrolla la opción de usar pociones, esto supondrá que te inventes algunas pociones para la 
                        version alpha del juego.'''
                        






                

            elif opcion == "2":
                jugador_nuevo.guardadoJugador()

            elif opcion == "3":
                print("Gracias por jugar, hasta la proxima!")
                break
            else:
                print("opción incorrecta.")
                                    






            


