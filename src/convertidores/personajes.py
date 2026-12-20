from typing import Optional
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from modelos.modelo_personaje import NPC
from utilidades.normalizacion import Normalizacion
class Personaje:
    def __init__(self, datos : dict, nombre : str):
        self.datos = datos
        self.nombre = nombre

    def npc(self)-> dict:
        npc_var = NPC
        npc_var["name"] = Normalizacion.nombre_personajes(self.nombre)
        npc_var["assetPath"] = self.datos.get("image", "characters/bf")
        npc_var["scale"] = self.datos.get("scale", 1)
        npc_var["isPixel"] = self.datos.get("no_antialiasing", False)
        npc_var["singTime"] = self.datos.get("sing_duration", 0)
        npc_var["healthIcon"]["id"] = self.datos.get("healthicon", "bf")
        npc_var["healthIcon"]["isPixel"] = self.datos.get("no_antialiasing", False)
        npc_var["flipX"] = self.datos.get("flip_x", False)
        npc_var["animations"] = self.animaciones()
        return npc_var


    def animaciones(self)-> list:
        animaciones = []
        for animacion in self.datos.get("animations", []):
            animaciones.append({
                "name" : animacion.get("anim", "idle"),
                "prefix" : animacion.get("name", "bf idle"),
                "frameIndices" : animacion.get("indices", []),
                "offsets" : animacion.get("offsets", [0, 0]),
                "frameRate" : animacion.get("fps", 24)
                })
        return animaciones