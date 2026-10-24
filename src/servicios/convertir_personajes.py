import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from infraestructura.json_io import Json
from utilidades.normalizacion import Normalizacion
from convertidores.personajes import Personaje
from servicios.crear_logs import Logs
class Convertir_personaje:
    def comenzar():
        try:
            cumple = False
            while not cumple:
                url = input("Ingresa la url del archivos de personajes que deseas convertir.\n")
                archivo_personaje = Json.leer(url)
                cumple = archivo_personaje

            cumple = False
            while not cumple:
                personaje = input("Que tipo de personaje es. NPC como senpai, BF o GF: ")
                personaje = Normalizacion.opciones_usuario(personaje)
                cumple = True if personaje != "" else False

            cumple = False
            while not cumple:
                es_pixel = input("El persomaje es pixel Si/No ? ")
                es_pixel = Normalizacion.opciones_usuario(es_pixel)
                cumple = True if es_pixel != "" else False

            if es_pixel == "si" or es_pixel == "s":
                es_pixel = True
            else:
                es_pixel = False

                #optener nombre de la url
            nombre = Normalizacion.nombre_ultimo_archivo(url)

            if personaje == "npc":
                personaje = Personaje(archivo_personaje, nombre, es_pixel).npc()
            elif personaje == "bf":
                personaje = Personaje(archivo_personaje, nombre, es_pixel).bf()
            elif personaje == "gf":
                personaje = Personaje(archivo_personaje, nombre, es_pixel).gf()
            else: 
                print("Ese tipo de personaje no existe.") 


            Json.guardar(nombre, personaje, "Personajes")    
            print("Personaje convertido con exito!")
        except Exception as e:
            Logs.crear(e, __file__)