from Jugador import Jugador
from enemigo import Enemigo
from mapa import Mapa
import os
import subprocess
#Función que permte ir limpiando la consola a medida que avanza el juego
def limpiar_consola():
    comando = ["cmd", "/c", "cls"] if os.name == "nt" else ["clear"]
    subprocess.run(comando, check=False)

while True: #Inicio del juego 
    limpiar_consola()
    print("JUEGUITO RANDOM RPG.\n\n")
    print("Seleccione una opción numerica.\n\n")
    print("1. Iniciar Nuevo Juego.")
    print("2. Continuar juego.")
    print("3. Salir del juego")
    opcion = int(input("opcion: "))
    
    
    #Se inicia una nueva partida
    if opcion == 1:
        limpiar_consola()
        #Creamos un nuevo jugador de clase "Jugador", asignandole el nombre y mostrando el mapa inicial
        jugador_nuevo = Jugador() 
        jugador_nuevo.asignar_nombre()
        print("\n\nBienvenido a tu nuevo hogar viajero, este es el mapa de tu nueva aventura.\n aún tenemos muchas zonas por descubrir,",
                  "pero no botes ganas, empecemos por algo simple")
        mapita = Mapa()
        mapita.mapa_novato()

        while True: #Se muestran las opciones disponibles estando ya en el mapa8+.
            limpiar_consola()
            print("Opciones:\n")
            print("1. Entrar a Praderas")
            print("2. Guardar juego")
            print("3. Salir")
            opcion = input("opcion: ").lower()
            #Al entrar a praderas se inicia el combate, generando un nuevo enemigo cada vez que el jugador vence al anterior
            if opcion == "1":
                print("Ha aparecido un enemigo!")
                enemigo = Enemigo()
                enemigo.asignacion_por_nivel(jugador_nuevo)

                while True:
                    limpiar_consola()
                    jugador_nuevo.estadisticasCombate(enemigo)
                    print("\nopciones:\n")
                    print("1. Atacar")
                    print("2. Usar pociones")
                    print("3. Retirarse de la batalla")
                    opcion_pelea = input("Ingrese una opción: ").lower()
                    limpiar_consola()
                    
                    if opcion_pelea == "1": #Atacamos al enemigo, y generamos uno nuevo en caso de que muera. También recuperamos recompensas al vencerlo
                        daño_al_enemigo = jugador_nuevo.ataque(enemigo)
                        daño_al_jugador = enemigo.ataque(jugador_nuevo)
                        input(f"Le quitaste {daño_al_enemigo} de vida... ")
                        enemigo.vida -= daño_al_enemigo              
                        input(f"{enemigo.nombre} te ha quitado {daño_al_jugador} de vida... ")
                        jugador_nuevo.vida -= daño_al_jugador  
                        if enemigo.vida <= 0: #Se genera un nuevo enemigo al vencer al anterior y filtramos experienfia y dinero
                            experiencia_recaudada = enemigo.experiencia
                            dinero_recaudado = enemigo.dinero
                            jugador_nuevo.dinero += dinero_recaudado
                            
                            experiencia_para_siguiente_nivel= jugador_nuevo.xp_para_siguiente_nivel()
                            experiencia_actual_jugador = jugador_nuevo.experiencia
                            
                            if experiencia_actual_jugador + experiencia_recaudada > experiencia_para_siguiente_nivel:
                                jugador_nuevo.experiencia += experiencia_recaudada
                                jugador_nuevo.experiencia -= jugador_nuevo.xp_para_siguiente_nivel()
                                jugador_nuevo.nivel += 1
                            elif experiencia_actual_jugador + experiencia_recaudada == experiencia_para_siguiente_nivel:
                                jugador_nuevo.experiencia = 0
                                jugador_nuevo.experiencia += 1
                            
                            else:
                                jugador_nuevo.experiencia += experiencia_recaudada
                            
                            enemigo.asignacion_por_nivel(jugador_nuevo)
                            
                    elif opcion_pelea == "2": #Abre el inventario del jugador y permite usar lo que el necesite
                        
                        continue
                    
                    elif opcion_pelea == "3":
                        break 
                        
            elif opcion == "2":
                jugador_nuevo.guardadoJugador()
                
            elif opcion == "3":
                print("Gracias por jugar, hasta la proxima!")
                break
            else:
                print("opción incorrecta.")
                                    






            


