#Zona de prueba de funciones

from Jugador import Jugador
from Enemigo import Enemigo
import os
import csv
import random as r
'''
for i in range(0,9):

    print("vida jugador",int(100*1.2**i),"nivel",i)
    print("vida s",int(r.randint(11,15)+(5*i)))
    print("Fuerza jugador",int(5*1.5**i),"nivel",i)
    print("fuerza s",int(r.randint(5,10)+(5*i)))
    print("resistencia jugador",int(10*1.3**i),"nivel",i)
    print("resistencia s",int(0+(5*i)))'''

enemigo = Enemigo()
jugador = Jugador()

enemigo.asignacion_por_nivel(jugador)

enemigo.estadisticas()

