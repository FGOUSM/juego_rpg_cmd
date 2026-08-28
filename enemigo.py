from Jugador import Jugador
import random as r


class Enemigo:
    def __init__(self, nombre = "", vida=0, fuerza =0, resistencia =0, experiencia = 0 , nivel = 0, habilidades = {}, dinero = 0):
      self.nombre = nombre
      self.vida = vida
      self.fuerza = fuerza
      self.resistencia = resistencia
      self.experiencia = experiencia
      self.habilidades = habilidades
      self.dinero = dinero

    def asignacion_por_nivel(self, jugador : Jugador): #Se construye el enemigo en base al nivel del jugador
          if jugador.nivel <= 4:
              nombres_posibles = ["Slime de pradera","Lobo Salvaje", "Jabalí Salvaje", "Espantapájaros Maldito", "Duende Asaltante"]
              probabilidades = [50, 25, 15, 7, 3]
              self.nombre = r.choices(nombres_posibles, weights=probabilidades, k=1)[0]

              if self.nombre == "Slime de pradera":
                  self.vida = r.randint(11,15)
                  self.fuerza = r.randint(5,10)
                  self.resistencia = 0
                  self.experiencia =r.randint(2,4)
                  self.dinero = (1,5)
              elif self.nombre == "Lobo Salvaje":
                  self.vida = r.randint(16,23)
                  self.fuerza = r.randint(5,10)
                  self.resistencia = 2
                  self.experiencia =r.randint(6,8)
                  self.dinero = (4,10)
              elif self.nombre == "Jabalí Salvaje":
                  self.vida = r.randint(24,32)
                  self.fuerza = r.randint(5,10)
                  self.resistencia = 5
                  self.experiencia =r.randint(3,5)
                  self.dinero = (1,5)
              elif self.nombre == "Espantapájaros Maldito":
                  self.vida = r.randint(33,43)
                  self.fuerza = r.randint(5,10)
                  self.resistencia = 6
                  self.experiencia =r.randint(3,5)
                  self.dinero = (1,5)
              elif self.nombre == "Duende Asaltante":
                  self.vida = r.randint(44,59)
                  self.fuerza = r.randint(20,35)
                  self.resistencia = 10
                  self.experiencia =r.randint(3,5)
                  self.dinero = ()

          if jugador.nivel > 4 and jugador.nivel <= 8:
            nombres_posibles = ["Slime de pradera","Lobo Salvaje", "Jabalí Salvaje", "Espantapájaros Maldito", "Duende Asaltante"]
            probabilidades = [50, 25, 15, 7, 3]
            self.nombre = r.choices(nombres_posibles, weights=probabilidades, k=1)[0]

            if self.nombre == "Slime de pradera":
                self.vida = r.randint(14,20)
                self.fuerza = r.randint(9,12)
                self.resistencia = 3
                self.experiencia =r.randint(5,8)
                self.dinero = r.randint(3,9)
            elif self.nombre == "Lobo Salvaje":
                self.vida = r.randint(22,28)
                self.fuerza = r.randint(8,13)
                self.resistencia = 6
                self.experiencia =r.randint(14,18)
                self.dinero = r.randint(4,10)
            elif self.nombre == "Jabalí Salvaje":
                self.vida = r.randint(30,34)
                self.fuerza = r.randint(12,15)
                self.resistencia = 9
                self.experiencia =r.randint(24,30)
                self.dinero = r.randint(15,18)
            elif self.nombre == "Espantapájaros Maldito":
                self.vida = r.randint(38,48)
                self.fuerza = r.randint(20,24)
                self.resistencia = 12
                self.experiencia =r.randint(38,50)
                self.dinero = r.randint(23,28)
            elif self.nombre == "Duende Asaltante":
                self.vida = r.randint(67,74)
                self.fuerza = r.randint(28,40)
                self.resistencia = 15
                self.experiencia =r.randint(70,92)
                self.dinero = r.randint(45,60)
                  
    def ataque(self,jugador: Jugador):
        return (self.fuerza) - (self.fuerza*(jugador.resistencia/100))

