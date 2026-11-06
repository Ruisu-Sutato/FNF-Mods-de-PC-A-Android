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
                gf_canta = seccion.get("gfSection", False)
                must = seccion.get("mustHitSection", False)
                for nota in seccion.get("sectionNotes", []):
                    tecla, alt = self._identificar(nota, alt, must, gf_canta)
                    if alt and not tiene_alt:
                        tiene_alt = True
                    instruccion.append(tecla)
            return instruccion , tiene_alt
        else:
            dificultades = {k: [] for k in self.datos["notes"]}
            for dificultad, secciones in self.datos["notes"].items():
                for seccion in secciones:
                    alt = seccion.get("altAnim", False)
                    gf_canta = seccion.get("gfSection", False)
                    must = seccion.get("mustHitSection", False)
                    for nota in seccion.get("sectionNotes", []):
                        tecla , alt = self._identificar(nota, alt, must, gf_canta)
                        if alt and not tiene_alt:
                            tiene_alt = True
                        dificultades[dificultad].append(tecla)
            return dificultades, tiene_alt


# Identifica y returna las propiedades de las teclas 
    def _identificar(self, teclas = list, alt = bool, must = bool, gf_canta = bool)-> dict | bool:
        d = teclas[1]
        if not must and not self.formato:
            d = (d + 4) % 8
        tecla = { "t": teclas[0], "d": d}
        if teclas[2] > 0:
            tecla.setdefault("l", teclas[2])
        if alt or teclas[-1] == "Alt Animation":
            tecla.setdefault("k", "alt")
            alt = True
        elif gf_canta or teclas[-1] == "GF Sing":
            tecla.setdefault("k", "gf_sing")
        if isinstance(teclas[-1], str):
            tecla.setdefault("k", teclas[-1])
        return tecla, alt