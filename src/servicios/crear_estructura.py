import sys
from pathlib import Path
import os
sys.path.append(str(Path(__file__).resolve().parent.parent))
from modelos.modelo_mod import MODELO_CARPETA, POLYMOD
from infraestructura.json_io import Json
from config.mods import Gestion_de_mods
from servicios.crear_logs import Logs
class Estructura_mod:
    def crear():
        try:
            cumple = False
            while not cumple:
                nombre = input("Que nombre quieres ponerle a tu mod?\n")
                cumple = True if nombre.lstrip() != "" else ""

            for carpetaI in MODELO_CARPETA:
                os.makedirs(f"{nombre}{carpetaI}", exist_ok=True)
                Json.guardar("_polymod_meta", POLYMOD, nombre)
            """print(os.path.exists("../confg/ajustes"))
            if os.path.exists("../confg/ajustes"):
                print("Hola error")
                Gestion_de_mods.crear_archivo()

            Gestion_de_mods.agregar_nuevo_mod(nombre)"""
        except Exception as e:
            Logs.crear(e, __file__)