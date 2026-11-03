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
            url = f"{url}/characters"
            archivos = File.encontrar_archivo(url, ".json")
            for archivo in archivos:
                archivo_personaje = Json.leer(f"{url}/{archivo}")
                    
                nombre = archivo.replace(".json", "")
            
                personaje = Personaje(archivo_personaje, nombre).npc()

                Json.guardar(nombre, personaje, "Nuevo Mod/data/characters")    
            print("Todos los personajes fueron convertidos!")
        except Exception as e:
            Logs.crear(e, __file__)