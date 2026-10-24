from typing import Optional
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from infraestructura.json_io import Json
class Gestion_de_mods:
    def crear_archivo():
        Json.guardar("mods", {"nombre" : []}, "src/config/ajustes")

    
    def agregar_nuevo_mod(nombre : str):
        archivo = Json.leer("config/ajustes/mods.json")
        print(archivo["nombre"])
        archivo["nombre"].append(nombre)
        Json.guardar("mods", archivo, "src/config/ajustes")