from enemigo import Enemigo
from Jugador import Jugador

class Pociones: #Clase que guarda todas las pociones del juego diferenciadas por nivel y categoría
    
    def __init__(self):
        pass
    
    def pociones_salud(self, jugador: Jugador):
        dict_pociones = {
            "10_vida":6,
            "25_vida": 15,
            "50_vida": 32,
            "75_vida": 55,
            "100_vida": 85,
        }
    def pociones_poder(self, jugador: Jugador):
        dict_pociones = {
            "5%_poder": 8,
            "10%_poder": 18,
            "20%_poder": 38,
            "35%_poder": 70,
            "50%_poder": 110,
        }
    def pociones_resistencia(self, jugador: Jugador):
        dict_pociones = {
            "5%_resistencia": 8,
            "10%_resistencia": 18,
            "20%_resistencia": 38,
            "35%_resistencia": 70,
            "50%_resistencia": 110,
        }
        

        