import typing
class Instrucciones:
    def __init__(self, datos):
        self.datos = datos

# Convierte y devuelve las instruciones de la cancion
    def convertir(self)-> dict | bool:
        self.formato = self.datos.get("format", False)
        if not self.formato:
            self.datos = self.datos["song"]

        tiene_alt = False

        if isinstance(self.datos.get("notes", []), list):
            instruccion = []
            for seccion in self.datos["notes"]:
                alt = seccion.get("altAnim", False) 
                if alt and not tiene_alt:
                    tiene_alt = True
                must = seccion.get("mustHitSection", False)
                for nota in seccion.get("sectionNotes", []):
                    instruccion.append(self._identificar(nota, alt, must))
            return {"normal" : instruccion}, tiene_alt
        else:
            dificultades = {k: [] for k in self.datos["notes"]}
            for dificultad, secciones in self.datos["notes"].items():
                for seccion in secciones:
                    alt = seccion.get("altAnim", False)
                    if alt and not tiene_alt:
                        tiene_alt = True
                    must = seccion.get("mustHitSection", False)
                    for nota in seccion.get("sectionNotes", []):
                        dificultades[dificultad].append(self._identificar(nota, alt, must))
            return dificultades, tiene_alt


# Identifica y returna las propiedades de las teclas 
    def _identificar(self, teclas = list, alt = bool, must = bool)-> dict:
        d = teclas[1]
        if not must and not self.formato:
            d = (d + 4) % 8
        tecla = { "t": teclas[0], "d": d}
        if teclas[2] > 0:
            tecla.setdefault("l", teclas[2])
        if alt or teclas[-1] == "Alt Animation":
            tecla.setdefault("k", "alt")
        return tecla