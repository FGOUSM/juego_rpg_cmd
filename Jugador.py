class Jugador: #Se construye la clase del juegador con atributos básicos, con mejoras previstas para más adelante
    def __init__(self, nombre = "jugador", vida=100, fuerza = 5, resistencia = 10, experiencia = 0 , nivel = 0, habilidades = {}, dinero = 0, inventario = []):
        self.nombre = nombre
        self.vida = vida
        self.fuerza = fuerza
        self.resistencia = resistencia
        self.experiencia = experiencia
        self.nivel = nivel
        self.habilidades = habilidades
        self.dinero = dinero
        self.inventario = inventario      
    

    def asignar_nombre(self): #Asigna el nombre del personaje

        nombre = input("Ingrese su nombre de jugador: ")
        self.nombre = nombre

    def estadisticas(self): #Muestra las estadisticas del jugador en pantalla

        print("MENU DE ESTADISTICAS\n")

        print(f"NOMBRE:        {self.nombre}")
        print(f"VIDA:          {self.vida}")
        print(f"FUERZA:        {self.fuerza}")
        print(f"RESISTENCIA:   {self.resistencia}")
        print(f"EXPERIENCIA:   {self.experiencia}")
        print(f"NIVEL:         {self.nivel}")
        print(f"HABILIDADES:   {self.habilidades}")
        print(f"DINERO:        {self.dinero}")
        print(f"INVENTARIO:    {self.inventario}")

    def guardadoJugador(self): #Guarda los datos del jugador 

        import csv, os
        
        encabezados_guardado = [
        "NOMBRE",
        "VIDA",
        "FUERZA",
        "RESISTENCIA",
        "EXPERIENCIA",
        "NIVEL",
        "HABILIDADES",
        "DINERO",
        "INVENTARIO",
                    ]

        archivo_existe = os.path.exists(r"./datos/guardado.csv")

        if archivo_existe == False:
            with open("./datos/guardado.csv", mode="w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f, delimiter=";")
                        
                # Escribe el encabezado solo si el archivo es nuevo               
                writer.writerow(encabezados_guardado)
               
            if archivo_existe == True:
                with open("./datos/guardado.csv", mode="w", newline="", encoding="utf-8") as f:
                    escribir = csv.writer(f, delimiter=";")
                    escribir.writerow(encabezados_guardado)
                    escribir.writerow(
                        [self.nombre, 
                        self.vida, 
                        self.fuerza, 
                        self.resistencia,
                        self.experiencia,
                        self.nivel,
                        self.habilidades,
                        self.habilidades,
                        self.dinero,
                        self.inventario])

    def cargarJugador(self, nombre): #Carga los datos del jugador desde el archivo guardado

        import csv, os

        archivo_existe = os.path.exists(r"./datos/guardado.csv")

        if archivo_existe == True:
            with open("./datos/guardado.csv", mode="r", newline="", encoding="utf-8") as f:
                reader = csv.reader(f, delimeter=";")
                for row in reader:
                    self.nombre = row[0]
                    self.vida = row[1]
                    self.fuerza = row[2]
                    self.resistencia = row[3]
                    self.experiencia = row[4]
                    self.nivel = row[5]
                    self.habilidades = row[6]
                    self.dinero = row[7]
                    self.inventario = row[8]

        else:
            print("no se pudo")
        