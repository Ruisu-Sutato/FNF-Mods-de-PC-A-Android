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

            if len(archivos) == 0:
                return

            print("\033[94mConvirtiendo personajes.\033[0m")
            for archivo in archivos:
                archivo_personaje = Json.leer(f"{url}/{archivo}")
                    
                nombre = archivo.replace(".json", "")
            
                personaje = Personaje(archivo_personaje, nombre).npc()

                Json.guardar(nombre, personaje, "Nuevo Mod/data/characters")    
            print("\033[94mTodos los personajes fueron convertidos!\033[0m")
        except Exception as e:
            Logs.crear(e, __file__)