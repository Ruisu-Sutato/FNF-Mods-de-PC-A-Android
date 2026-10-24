import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from modelos.modelo_dialogos import DIALOGOS
from infraestructura.json_io import Json
from convertidores.dialogos import Dialogos
from utilidades.normalizacion import Normalizacion
class Convertir_dialogos:
    def comenzar():
        dialogos = DIALOGOS
        cumple = False
        while not cumple:
            archivo_dialogos = input("Ingresa la url del archivo de diálogos.\n")
            archivo_dialogos = Json.leer(archivo_dialogos)
            cumple = archivo_dialogos

        contenido = Dialogos.convertir(archivo_dialogos)

        dialogos["dialogue"] = contenido
        cumple = False
        while not cumple:
            nombre = input("Cual es el nombre de la canción a la que le pertenecen estos diálogos?\n")
            cumple = True if nombre.lstrip() != "" else False
        nombre = Normalizacion.nombre_archivo_canciones(nombre)

        Json.guardar(nombre, dialogos, "Diálogos")
        print("Diálogos convertidos con exito!")


