from typing import Optional
class Speakers:
    def __init__(self, datos):
        self.datos = datos

    def convertir(self) -> dict:
        speaker = {
            "assetPath" : f"dialogue/{self.datos.get('image', 'senpai')}",
            "scale" : self.datos.get("scale", 1),
            "offsets" : self.datos.get("position", [0, 0]),
            "isPixel" : self.datos.get("no_antialiasing", False),
            "animations" : self.animaciones()
        }
        return speaker

    def animaciones(self)-> list:
        return_animaciones = []
        for animacion in self.datos.get("animations", []):
            return_animaciones.append({
                "name" : animacion.get("anim", "Vacio"),
                "prefix" : animacion.get("loop_name", "Vacio")
            })
        return return_animaciones


