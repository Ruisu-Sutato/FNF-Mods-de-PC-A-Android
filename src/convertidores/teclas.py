import typing
class Instrucciones:
    def __init__(self, datos):
        self.datos = datos
        self.propiedades = {
            "player" : {
                "sing_alt" : False
            },
            "oponente" :{
                "sing_alt" : False
            },
            "gf_sing" : {
                "sing" : False,
                "sing_alt" : False
            }
        }

# Convierte y devuelve las instruciones de la cancion
    def convertir(self)-> dict:
        self.formato = self.datos.get("format", False)
        if not self.formato:
            self.datos = self.datos["song"]

        if isinstance(self.datos.get("notes", []), list):
            instruccion = []
            for seccion in self.datos["notes"]:

                propiedades_seccion = {
                    "alt" : seccion.get("altAnim", False),
                    "gf_sing" : seccion.get("gfSection", False),
                    "must" : seccion.get("mustHitSection", False)
                }


                for nota in seccion.get("sectionNotes", []):
                    tecla = self._identificar(nota, propiedades_seccion)
                    instruccion.append(tecla)
            return instruccion , self.propiedades
        else:
            dificultades = {k: [] for k in self.datos["notes"]}
            for dificultad, secciones in self.datos["notes"].items():
                for seccion in secciones:

                    propiedades_seccion = {
                        "alt" : seccion.get("altAnim", False),
                        "gf_sing" : seccion.get("gfSection", False),
                        "must" : seccion.get("mustHitSection", False)
                    }
                    
                    for nota in seccion.get("sectionNotes", []):
                        tecla = self._identificar(nota, propiedades_seccion)
                        dificultades[dificultad].append(tecla)
            return dificultades, self.propiedades


# Identifica y returna las propiedades de las teclas 
    def _identificar(self, teclas = list, propiedades_seccion = dict())-> dict:
        d = teclas[1]
        if not propiedades_seccion["must"] and not self.formato:
            d = (d + 4) % 8
        tecla = { "t": teclas[0], "d": d}
        if len(teclas) > 2 and teclas[2] > 0:
            tecla.setdefault("l", teclas[2])

        alt = True if (len(teclas) > 3 and teclas[3] == "Alt Animation") or propiedades_seccion["alt"] else False
        gf_sing = propiedades_seccion["gf_sing"]

        if alt and gf_sing:
            tecla.setdefault("k", "alt_gf_sing")
        elif alt:
            tecla.setdefault("k", "alt")
        elif gf_sing:
            tecla.setdefault("k", "gf_sing")

        k = teclas[3] if len(teclas) > 3 and teclas != "Alt Animation" else False

        if k:
            tecla.setdefault("k", k)

        self.propiedades_cancion({
            "alt" : alt,
            "gf_sing" : gf_sing,
            "must" : propiedades_seccion["must"]
        })

        return tecla

    def propiedades_cancion(self, propiedades_seccion = dict()):
        if propiedades_seccion["alt"] and not propiedades_seccion["gf_sing"]:
            if propiedades_seccion["must"]:
                self.propiedades["player"]["sing_alt"] = True
            else:
                self.propiedades["oponente"]["sing_alt"] = False

        if propiedades_seccion["gf_sing"] and not propiedades_seccion["alt"]:
            self.propiedades["gf_sing"]["sing"] = True
        elif propiedades_seccion["gf_sing"] and propiedades_seccion["alt"]:
            self.propiedades["gf_sing"]["sing_alt"] = True