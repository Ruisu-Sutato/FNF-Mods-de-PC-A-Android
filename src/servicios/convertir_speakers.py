import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from modelos.modelo_speakers import SPEAKERS
from convertidores.speakers import Speakers
from infraestructura.json_io import Json
from infraestructura.file_io import File
from utilidades.normalizacion import Normalizacion
from servicios.crear_logs import Logs
class Convertir_speakers:
    def comenzar(url : str):
        try:
            print(" Speakers ".center(63, "-"))
            url = f"{url}/images/dialogue"
            speakers = SPEAKERS
            archivos = File.encontrar_archivo(url, ".json")

            for archivo in archivos:
                datos = Json.leer(f"{url}/{archivo}")

                nombre = Normalizacion.nombre_ultimo_archivo(archivo).capitalize()
                datos = Speakers(datos).convertir()

                cumple = False
                while not cumple:
                    es_pixel = input(f"El persomaje {nombre} es pixel Si/No ? ")
                    es_pixel = Normalizacion.opciones_usuario(es_pixel)
                    cumple = True if es_pixel != "" else False

                if es_pixel == "si" or es_pixel == "s":
                    es_pixel = True
                else:
                    es_pixel = False

                speakers["name"] = nombre
                speakers["isPixel"] = es_pixel
                speakers["scale"] = datos["scale"]
                speakers["offsets"] = datos["offsets"]
                speakers["assetPath"] = datos["assetPath"]
                speakers["animations"] = datos["animations"]

                Json.guardar(nombre.lower(), speakers, "Nuevo Mod/data/dialogue/speakers")
                print("Speaker convertido con exito!")
        except Exception as e:
            Logs.crear(e, __file__)