import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from modelos.modelo_semana import SEMANA
from infraestructura.json_io import Json
from infraestructura.file_io import File
from convertidores.semanas import Semanas
from utilidades.normalizacion import Normalizacion

class Semana:
    def comenzar(url : str):
        print("Convirtiendo Semanas")
        semana = SEMANA
        url = f"{url}/weeks"

        archivos = File.encontrar_archivo(url, ".json")
        for archivo in archivos:
            archivo_semana = Json.leer(f"{url}/{archivo}")

            datos_semana = Semanas.convertir(archivo_semana)

            semana["name"] = datos_semana["name"]
            semana["capsule"]["name"] = datos_semana["capsule"]["name"]
            semana["songs"] = datos_semana["songs"]
            semana["visible"] = datos_semana["visible"]

            Json.guardar(archivo.replace(".json", ""), semana, "Nuevo Mod/data/levels")
        print("Semanas convertidas con exito!")