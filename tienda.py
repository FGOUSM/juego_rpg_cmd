from pociones import Pociones
import os
import subprocess

#Función que permte ir limpiando la consola a medida que avanza el juego
def limpiar_consola():
    comando = ["cmd", "/c", "cls"] if os.name == "nt" else ["clear"]
    subprocess.run(comando, check=False)

class Tienda:
    def __init__(self):
        pass
    
    def mostrar_tienda(self):
        
        lista_opciones = [1,2,3,4,5,6]
        
        while True:
            limpiar_consola()
            print("1. Pociones")
            print("2. Armas")
            print("3. Armaduras")
            print("4. Salir")
            print('\n')
            
            opcion = input("ingrese una opción")
            
            if opcion == 4:
                break
            elif opcion == 1:
            
                while True:
                    limpiar_consola()
                    if opcion == 1:
                        print("1. 10_vida")
                        print("2. 25_vida")
                        print("3. 50_vida")
                        print("4. 75_vida")
                        print("5. 100_vida\n")
                        
                        print("6. Retroceder")
                        opcion_local = input("¿Desea comprar? indique el numero de pocion: ")
                        
                        if opcion_local == 6: 
                            break
                        
                        elif opcion_local in lista_opciones and opcion_local != 6:
                            print("1. Retroceder\n")
                            
                            opcion_compra = input("Cuantas desea comprar?: ")
                            
                            if opcion_compra == 1:
                                
                                
                        
                        
                    
                    
                    
                    
                
            
            
        
