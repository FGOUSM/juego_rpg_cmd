
def xp_para_siguiente_nivel(nivel: int):
    if nivel >= 50:
        return 0  # Tope alcanzado
    return int(12 * nivel + 1.8 * (nivel ** 2))

class Jugador: #Se construye la clase del juegador con atributos básicos, con mejoras previstas para más adelante

    def __init__(self, nombre = "jugador", vida=100, fuerza = 5, resistencia = 10, experiencia = 0 , nivel = 1, dinero = 0, 
        inventario = {
                        "armas": [],
                        "armaduras": [],
                        "pociones": [],
                        }):
        self.nombre = nombre
        self.vida = vida
        self.fuerza = fuerza
        self.resistencia = resistencia
        self.experiencia = experiencia
        self.nivel = nivel
        self.dinero = dinero
        self.inventario = inventario      
    

    def asignar_nombre(self): #Asigna el nombre del personaje

        nombre = input("Ingrese su nombre de jugador: ")
        self.nombre = nombre



    def estadisticas(self):
        print(f"NOMBRE:        {self.nombre}")
        print(f"VIDA:          {self.vida}")         
        print(f"FUERZA:        {self.fuerza}") 
        print(f"RESISTENCIA:   {self.resistencia}")  
        print(f"EXPERIENCIA:   {self.experiencia}")  
        print(f"NIVEL:         {self.nivel}")       
        print(f"DINERO:        {self.dinero}")
        print(f"INVENTARIO:    {self.inventario}")
        

    def estadisticasCombate(self, enemigo): #Muestra las estadisticas del jugador en pantalla

        print("MENU DE ESTADISTICAS\n")

        print(f"NOMBRE:        {self.nombre}        \t\t\t  NOMBRE:          {enemigo.nombre}")
        print(f"VIDA:          {self.vida}          \t\t\t  VIDA:            {enemigo.vida}")
        print(f"FUERZA:        {self.fuerza}        \t\t\t  FUERZA:          {enemigo.fuerza}")
        print(f"RESISTENCIA:   {self.resistencia}   \t\t\t\t  RESISTENCIA:     {enemigo.resistencia}")
        print(f"EXPERIENCIA:   {self.experiencia}   \t\t\t\t  EXPERIENCIA:     {enemigo.experiencia}")
        print(f"NIVEL:         {self.nivel}         \t\t\t  DINERO:          {enemigo.dinero}")
        print(f"DINERO:        {self.dinero}")
        print(f"INVENTARIO:    {self.inventario}")
        print(f"EXPERIENCIA PARA SIGUIENTE NIVEL {xp_para_siguiente_nivel(self.nivel)}")

    def guardadoJugador(self): #Guarda los datos del jugador 

        import csv, os #Importamos librerias para el guardado de datos
        
        encabezados_guardado = [ 
        "NOMBRE",
        "VIDA",
        "FUERZA",
        "RESISTENCIA",         #Necesarios para identificar los atributos del jugador en la lectura del archivo csv
        "EXPERIENCIA",
        "NIVEL",
        "DINERO",
        "INVENTARIO",
                    ] 

        archivo_existe = os.path.exists(r"./datos/guardado.csv") #Retorna True o False en base a la existencia del archivo

        if archivo_existe == False:
            with open("./datos/guardado.csv", mode="w", newline="", encoding="utf-8") as f:
                escribir = csv.writer(f, delimiter=";")
                        
                '''Debido a que el modo escritura "W" siempre sobreescribira el archivo incontables veces, se volverá a integrar el
                encabezado en cada guardado del archivo por motivos lógicos'''       

                escribir.writerow(encabezados_guardado)
                escribir.writerow(
                                [self.nombre, 
                                self.vida, 
                                self.fuerza, 
                                self.resistencia,
                                self.experiencia,
                                self.nivel,
                                self.dinero,
                                self.inventario])
        elif archivo_existe == True:
            with open("./datos/guardado.csv", mode="w", newline="", encoding="utf-8") as f:
                escribir = csv.writer(f, delimiter=";")

                '''Debido a que el modo escritura "W" siempre sobreescribira el archivo incontables veces, de volverá a integrar el
                encabezado en cada guardado del archivo por motivos lógicos'''

                escribir.writerow(encabezados_guardado)
                escribir.writerow(
                    [self.nombre, 
                    self.vida, 
                    self.fuerza, 
                    self.resistencia,
                    self.experiencia,
                    self.nivel,
                    self.dinero,
                    self.inventario])

    def cargarJugador(self, nombre): #Carga los datos del jugador desde el archivo guardado

        import csv, os

        archivo_existe = os.path.exists(r"./datos/guardado.csv") #Buscamos el archivo en la carpeta de datos y comprobamos su existencia
        if archivo_existe == True:
            with open("./datos/guardado.csv", mode="r", newline="", encoding="utf-8") as f:
                reader = csv.reader(f, delimeter=";")
                for row in reader: #Obtenemos los datos de cada columna
                    self.nombre = row[0]
                    self.vida = row[1]
                    self.fuerza = row[2]
                    self.resistencia = row[3]
                    self.experiencia = row[4]
                    self.nivel = row[5]
                    self.dinero = row[6]
                    self.inventario = row[7]
        else:
            print("no se pudo")



    '''El jugador deberá contemplar 3 opciones al momento de ingresar a una pelea:

        1. Atacar (Con la variante de arma y uso de habilidades)
        2. Usar pociones
        3. Abandonar la pelea y perder puntos de experiencia en el proceso     
                
                '''        

    def ataque(self,enemigo): #Función de ataque, le hará daño al Jugador
        
        return (self.fuerza) - (self.fuerza*(enemigo.resistencia/100))
        

    def usar_inventario(self):    
        for i in self.inventario:
            print(f"{i}:",self.inventario[i])
    
    def xp_para_siguiente_nivel(self):
        if self.nivel >= 50:
            return 0  # Tope alcanzado
        return int(12 * self.nivel + 1.8 * (self.nivel ** 2))
            

    
        