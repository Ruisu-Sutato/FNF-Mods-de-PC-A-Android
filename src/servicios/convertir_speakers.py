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
            url = f"{url}/images/dialogue"
            speakers = SPEAKERS
            archivos = File.encontrar_archivo(url, ".json")

            if len(archivos) == 0:
                return

            print("\033[94mConvirtiendo speakers.\033[0m")
            for archivo in archivos:
                datos = Json.leer(f"{url}/{archivo}")

                nombre = Normalizacion.nombre_ultimo_archivo(archivo).capitalize()
                datos = Speakers(datos).convertir()

                speakers["name"] = nombre
                speakers["scale"] = datos["scale"]
                speakers["offsets"] = datos["offsets"]
                speakers["assetPath"] = datos["assetPath"]
                speakers["animations"] = datos["animations"]

                Json.guardar(nombre.lower(), speakers, "Nuevo Mod/data/dialogue/speakers")
            print("\033[94mSpeakers convertidas con exito!\033[0m")
        except Exception as e:
            Logs.crear(e, __file__)