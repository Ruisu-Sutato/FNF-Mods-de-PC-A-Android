import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from modelos.modelo_semana import SEMANA
from infraestructura.json_io import Json
from convertidores.semanas import Semanas
from utilidades.normalizacion import Normalizacion

class Semana:
    def comenzar():
        semana = SEMANA
        cumple = False
        while not cumple:
            archivo_semana = input("Ingresa la url del archivo de la semana (Week).\n")
            archivo_semana = Json.leer(archivo_semana)
            cumple = archivo_semana

        datos_semana = Semanas.convertir(archivo_semana)

        semana["name"] = datos_semana["name"]
        semana["capsule"]["name"] = datos_semana["capsule"]["name"]
        semana["songs"] = datos_semana["songs"]

        nombre = Normalizacion.nombre_archivo_canciones(semana["capsule"]["name"])
        Json.guardar(nombre, semana, "Week")
        print("Semana convertida con exito!")

        
