from Jugador import Jugador
import random as r
from 

class Enemigo:
    def __init__(self, nombre , vida, fuerza , resistencia, experiencia, nivel, habilidades, dinero):
            pass

    def asignacion_por_nivel(self, jugador : Jugador): #Se construye el enemigo en base al nivel del jugador
          if jugador.nivel <= 4:
                nombres_posibles = ["Slime de pradera","Lobo Salvaje", "Jabalí Salvaje", "Espantapájaros Maldito", "Duende Asaltante"]
                probabilidades = [50, 25, 15, 7, 3]
                self.nombre = r.choices(nombres_posibles, weights=probabilidades, k=1)[0]
             
          

