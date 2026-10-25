import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from infraestructura.json_io import Json
from infraestructura.file_io import File
from utilidades.normalizacion import Normalizacion
from convertidores.personajes import Personaje
from servicios.crear_logs import Logs
class Convertir_personaje:
    def comenzar(url : str):
        try:
            print(" Personajes ".center(63, "-"))
            url = f"{url}/characters"
            archivos = File.encontrar_archivo(url, ".json")
            for archivo in archivos:
                archivo_personaje = Json.leer(f"{url}/{archivo}")
                    
                nombre = archivo.replace(".json", "")


                cumple = False
                while not cumple:
                    es_pixel = input(f"El persomaje {nombre} es pixel Si/No ? ")
                    es_pixel = Normalizacion.opciones_usuario(es_pixel)

                    if es_pixel == "si" or es_pixel == "s":
                        es_pixel = True
                        cumple = True 
                    elif es_pixel == "no" or es_pixel == "N":
                        es_pixel = False
                        cumple = True 
                    else:
                        cumple = False

                cumple = False
                while not cumple:
                    personaje = input(f"Que tipo de personaje es {nombre}? NPC como senpai, BF o GF: ")
                    personaje = Normalizacion.opciones_usuario(personaje)

                    if personaje == "npc":
                        personaje = Personaje(archivo_personaje, nombre, es_pixel).npc()
                        cumple = True
                    elif personaje == "bf":
                        personaje = Personaje(archivo_personaje, nombre, es_pixel).bf()
                        cumple = True
                    elif personaje == "gf":
                        personaje = Personaje(archivo_personaje, nombre, es_pixel).gf()
                        cumple = True
                    else: 
                        print("Ese tipo de personaje no existe.")
                        cumple = False

                Json.guardar(nombre, personaje, "Nuevo Mod/data/characters")    
                print("Personaje convertido con exito!")
            print("Todos los personajes fueron convertidos!")
        except Exception as e:
            Logs.crear(e, __file__)