from typing import Optional
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from modelos.modelo_personaje import NPC, GF, BF
from utilidades.normalizacion import Normalizacion
class Personaje:
    def __init__(self, datos : dict, nombre : str, es_pixel : bool):
        self.datos = datos
        self.es_pixel = es_pixel
        self.nombre = nombre

    def bf(self)-> dict:
        bf_var = BF
        bf_var = self.estructura(bf_var)
        bf_var["singTime"] = self.datos.get("sing_duration", 0)
        bf_var["healthIcon"]["id"] = self.datos.get("healthicon", "bf")
        bf_var["flipX"] = self.datos.get("flip_x", False)
        bf_var["animations"] = self.animaciones()
        return bf_var

    def npc(self)-> dict:
        npc_var = NPC
        npc_var = self.estructura(npc_var)
        npc_var["singTime"] = self.datos.get("sing_duration", 0)
        npc_var["healthIcon"]["id"] = self.datos.get("healthicon", "bf")
        npc_var["flipX"] = self.datos.get("flip_x", False)
        npc_var["animations"] = self.animaciones()
        return npc_var

    def gf(self)-> dict:
        gf_var = GF
        gf_var = self.estructura(gf_var)
        gf_var["animations"] = self.animaciones()
        return gf_var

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

    def estructura(self, var) -> dict:
        var["name"] = Normalizacion.nombre_personajes(self.nombre)
        var["assetPath"] = self.datos.get("image", "characters/bf")
        var["scale"] = self.datos.get("scale", 4)
        var["isPixel"] = self.es_pixel
        return var