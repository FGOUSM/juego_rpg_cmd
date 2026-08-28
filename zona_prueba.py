from Jugador import Jugador
import os
import csv
import random as r

for i in range(0,9):

    print(int(5*1.5**i), "FACTOR: ", i)
    print(int(100*1.2**i), "FACTOR: ", i)
    print(int(r.randint(5,10)+(5*i)))
