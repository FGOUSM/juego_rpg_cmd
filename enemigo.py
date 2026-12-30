# Se importan librerias, funciones o metodos a utilizar
import random as r

class Enemigo: #Inicialización del constructor de Enemigo 
    
    
    def __init__(self, nombre = "", vida=0, fuerza =0, resistencia =0, experiencia = 0, dinero = 0):
      self.nombre = nombre
      self.vida = vida
      self.fuerza = fuerza
      self.resistencia = resistencia
      self.experiencia = experiencia
      self.dinero = dinero

    def asignacion_por_nivel(self,jugador): #Se construye el enemigo en base al nivel del jugador

            #Manejo de spawn con sistema de probabilidades
            nombres_posibles = ["Slime de pradera","Lobo Salvaje", "Jabalí Salvaje", "Espantapájaros Maldito", "Duende Asaltante"]
            probabilidades = [50, 25, 15, 7, 3]
            self.nombre = r.choices(nombres_posibles, weights=probabilidades, k=1)[0]

            '''La estadística del enemigo se calcula directamente por el factor "Nivel del jugador", acompañada de un randint que servirá de base
            para que el enemigo construya sus atributos'''

            if self.nombre == "Slime de pradera":
                self.vida = r.randint(11,15)+(5*jugador.nivel)
                self.fuerza = r.randint(5,10)+(5*jugador.nivel)
                self.resistencia = 0+(5*jugador.nivel)
                self.experiencia =r.randint(2,4)+(2*jugador.nivel)
                self.dinero = r.randint(1,5)+(1*jugador.nivel)
            elif self.nombre == "Lobo Salvaje":
                self.vida = r.randint(16,23)+(4*jugador.nivel)
                self.fuerza = r.randint(5,10)+(2*jugador.nivel)
                self.resistencia = 2+(2*jugador.nivel)
                self.experiencia =r.randint(6,8)+(2*jugador.nivel)
                self.dinero = r.randint(4,10)+(2*jugador.nivel)
            elif self.nombre == "Jabalí Salvaje":
                self.vida = r.randint(24,32)+(2*jugador.nivel)
                self.fuerza = r.randint(5,10)+(2*jugador.nivel)
                self.resistencia = 5+(2*jugador.nivel)
                self.experiencia =r.randint(3,5)+(2*jugador.nivel)
                self.dinero = r.randint(7,13)+(2*jugador.nivel)
            elif self.nombre == "Espantapájaros Maldito":
                self.vida = r.randint(33,43)+(2*jugador.nivel)
                self.fuerza = r.randint(5,10)+(2*jugador.nivel)
                self.resistencia = 6+(2*jugador.nivel)
                self.experiencia =r.randint(3,5)+(2*jugador.nivel)
                self.dinero = r.randint(15,20)+(2*jugador.nivel)
            elif self.nombre == "Duende Asaltante":
                self.vida = r.randint(44,59)+(2*jugador.nivel)
                self.fuerza = r.randint(20,35)+(2*jugador.nivel)
                self.resistencia = 10+(2*jugador.nivel)
                self.experiencia =r.randint(3,5)+(2*jugador.nivel)
                self.dinero = r.randint(25,30)+(2*jugador.nivel)

    def estadisticas(self): #Muestra las estadisticas del jugador en pantalla

        print("MENU DE ESTADISTICAS\n")

        print(f"NOMBRE:        {self.nombre}")
        print(f"VIDA:          {self.vida}")
        print(f"FUERZA:        {self.fuerza}")
        print(f"RESISTENCIA:   {self.resistencia}")
        print(f"EXPERIENCIA:   {self.experiencia}")
        print(f"DINERO:        {self.dinero}")

                  
    def ataque(self,jugador): #Función de ataque, le hará daño al Jugador
        return (self.fuerza) - (self.fuerza*(jugador.resistencia/100))
