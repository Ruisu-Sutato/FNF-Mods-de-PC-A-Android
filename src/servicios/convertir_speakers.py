import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from modelos.modelo_speakers import SPEAKERS
from convertidores.speakers import Speakers
from infraestructura.json_io import Json
from utilidades.normalizacion import Normalizacion
from servicios.crear_logs import Logs
class Convertir_speakers:
    def comenzar():
        try:
            speakers = SPEAKERS
            cumple = False
            while not cumple:
                url = input("Ingresa la url del archivo de la speakers.\n")
                datos = Json.leer(url)
                cumple = datos

            datos = Speakers(datos).convertir()

            cumple = False
            while not cumple:
                es_pixel = input("El persomaje es pixel Si/No ? ")
                es_pixel = Normalizacion.opciones_usuario(es_pixel)
                cumple = True if es_pixel != "" else False

            if es_pixel == "si" or es_pixel == "s":
                es_pixel = True
            else:
                es_pixel = False

            nombre = Normalizacion.nombre_ultimo_archivo(url).capitalize()
            speakers["name"] = nombre
            speakers["isPixel"] = es_pixel
            speakers["scale"] = datos["scale"]
            speakers["offsets"] = datos["offsets"]
            speakers["assetPath"] = datos["assetPath"]
            speakers["animations"] = datos["animations"]

            Json.guardar(nombre.lower(), speakers, "speakers")
            print("Speaker convertido con exito!")
        except Exception as e:
            Logs.crear(e, __file__)