import typing
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from utilidades.normalizacion import Normalizacion
class Semanas:
    def convertir(datos)-> dict:
        canciones = []
        for cancion in datos.get("songs", []):
            canciones.append(Normalizacion.nombre_archivo_canciones(cancion[0]))
        return {"name" : datos.get("storyName", "New Week"),
                "capsule": {
                    "name": datos.get("weekName", "New Week")
                    },
                    "visible" : False if datos.get("hideStoryMode",True) else True,
                "songs" : canciones
                }