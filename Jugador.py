class Jugador: #Se construye la clase del juegador con atributos básicos, con mejoras previstas para más adelante
    def __init__(self, nombre = "jugador", vida=100, fuerza = 5, resistencia = 10, experiencia = 0 , nivel = 0, habilidades = {}, dinero = 0, inventario = [], puntos = 0):
        self.nombre = nombre
        self.vida = vida
        self.fuerza = fuerza
        self.resistencia = resistencia
        self.experiencia = experiencia
        self.nivel = nivel
        self.habilidades = habilidades
        self.dinero = dinero
        self.inventario = inventario      

    #Se definen las funciones que setupean los atributos básicos
    

    def nombre(self):

        nombre = input("Ingrese su nombre de jugador: ")
        self.nombre = nombre

    def estadisticas(self):

        print("MENU DE ESTADISTICAS\n")

        print(f"NOMBRE:      {self.nombre}")
        print(f"VIDA:        {self.vida}")
        print(f"FUERZA:      {self.fuerza}")
        print(f"RESISTENCIA: {self.resistencia}")
        print(f"EXPERIENCIA: {self.experiencia}")
        print(f"NIVEL:       {self.nivel}")
        print(f"HABILIDADES: {self.habilidades}")
        print(f"DINERO:      {self.dinero}")
        print(f"INVENTARIO:  {self.inventario}")
        print(f"PUNTOS:      {self.puntos}")

    



                

