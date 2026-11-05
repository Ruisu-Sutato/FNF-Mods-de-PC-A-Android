import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from servicios.convertir_data import Data
from servicios.convertir_personajes import Convertir_personaje
from servicios.convertir_semana import Semana
from servicios.convertir_speakers import Convertir_speakers
from infraestructura.json_io import Json
from modelos.modelo_mod import POLYMOD
from servicios.copiar_archivos import Copiar_archivos_mod

def comenzar():
    cumple = False
    while not cumple:
        url = input("Ingresa la url de la carpeta principal del mod que deseas convertir.\n")
        cumple = True if url != "" else False

    print("Convirtiendo Mod")
    Data().comenzar(url)
    Semana.comenzar(url)
    Convertir_speakers.comenzar(url)
    Convertir_personaje.comenzar(url)
    Copiar_archivos_mod(url).copiar_todo()

    Json.guardar("_polymod_meta", POLYMOD, "Nuevo Mod")
    print("\rMod convertido con exito!")
    