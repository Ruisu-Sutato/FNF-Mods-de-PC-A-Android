from convertidores.semanas import Semanas
from modelos.modelo_semana import SEMANA
from infraestructura.json_io import Json
from infraestructura.file_io import File
from utilidades.normalizacion import Normalizacion
class Semana_personalizada:
    def comenzar(self):
        print(" Week ".center(38, "-"))
        print("Metodos de creación de semanas personalizada.")
        print("Canción - Ingresa canción a canción.")
        print("Carpeta - Ingresa la url de la carpeta que contiene todas las canciones.")

        cumple = False
        while not cumple:
            opcion = input("Que metodo deseas usar? : ")
            cumple = True if opcion.strip() != "" else False

        opcion = Normalizacion.opciones_usuario(opcion)

        if opcion == "cancion":
            self.cancion_a_cancion()
        elif opcion == "carpeta":
            self.carpeta()
        else:
            print("La opcion no es valida.")
            return

    def cancion_a_cancion(self):
        canciones = []
        fin = False
        print("Para terminar escribe fin.")
        while not fin:
            opcion = input("Ingresa el nombre de la canción: ")
            fin = True if opcion.lower() == "fin" else False
            if opcion.lower() != "" and not fin:
                canciones.append(opcion)

        if len(canciones) == 0:
            print("No ingresaste ninguna canción")
            return

        self.crear_semana(canciones)

    def carpeta(self):
        cumple = False
        while not cumple:
            url = input("Ingresa la url de la carpeta que contiene las canciones.\n")
            cumple = True if url.strip() != "" else False

        carpetas = File.leerCarpetas(url)

        if len(carpetas) == 0:
            print("La carpeta no tiene canciones!")
            return

        self.crear_semana(carpetas)

        

    def crear_semana(self, canciones = list):
        semana = SEMANA

        semana["songs"] = canciones

        print("Semana creada con exito!")

        Json.guardar("New Week", semana, "weeks")

        
    

