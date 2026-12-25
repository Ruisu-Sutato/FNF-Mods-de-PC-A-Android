import typing
from servicios.crear_logs import Logs
class Evento:
    def __init__(self, datos, eventos):
        self.datos = datos
        self.eventos = eventos
        self.instrucciones = []
        self.evento_alt_idle = False

    def convertir(self) -> list:
        self._identifica_camera_evento()
        self._identificar_eventos()
        return self.instrucciones, self.evento_alt_idle

# Identifica el formato y envia los datos segun dicho formato
    def _identifica_camera_evento(self):
        if not self.datos.get("format", False):
            self.datos = self.datos["song"]
        if isinstance(self.datos["notes"], list):
            secciones = self.datos["notes"]
        else:
            dificultad = list(self.datos["notes"])
            secciones = self.datos["notes"][dificultad[-1]]
        self._convertir_focus_camera_evento(secciones)


# Crea los Focus Camera
    def _convertir_focus_camera_evento(self, secciones):
        for propiedad in secciones:
            must = propiedad.get("mustHitSection", False)
            self.instrucciones.append({ "t": 0 if len(propiedad["sectionNotes"]) == 0 else propiedad["sectionNotes"][0][0],
            "e": "FocusCamera", "v": { "char": 0 if must else 1, "x": 0, "y": 0 }})

# Identifica el formato de los eventos y los envia a convertir
    def _identificar_eventos(self):
        if self.eventos.get("format", False):
            eventosFuncion = self.eventos.get("events", [])
        else:
            eventosFuncion = self.eventos["song"].get("events", [])
        for seccion in eventosFuncion:
            tiempo = seccion[0]
            for evento in seccion[1]:
                self.instrucciones.append(self._convertir_eventos(tiempo, evento))

# Convierte los eventos
    def _convertir_eventos(self, tiempo = int, evento = list[str]) -> dict:
        if evento[0] == "Add Camera Zoom":
            return {"t" : tiempo, "e" : "ZoomCamera", 
            "v" : { "duration": float(evento[2]) if evento[2] != '' else 0,
            "ease": "expoOut", "mode": "stage", "zoom":  float(evento[1]) +1 }}
        elif evento[0] == "Play Animation":
            target = "bf"
            if evento[2] == "2" or evento[2] == "0" or evento[2] == "Dad":
                target = "dad"
            elif evento[2] == "1" or evento[2] == "BF":
                target = "bf"
            elif evento[2] == "GF":
                target = "gf"
            else:
                target = evento[2]
            return {"t": tiempo,
            "e": "PlayAnimation",
            "v": { "anim": evento[1], "force": True, "target": target}}
        elif evento[0] == "Alt Idle Animation":
            if evento[1].lower() == "dad" or evento[1] == "0":
                v1 = "0"
            elif evento[1].lower() == "gf" or evento[1] == "1":
                v1 = "1"
            elif evento[1].lower() == "bf" or evento[1] == "2":
                v1 = "2"
            else:
                v1 = "0"
            self.evento_alt_idle = True
            return {"t" : tiempo, "e" : "alt_idle", "v" : { "v1": v1, "v2":  evento[2]}}
        elif evento[0] == "Hey!":
            return {"t": tiempo,
            "e": "PlayAnimation",
            "v": { "anim": "hey", "force": True, "target": "bf"}}
        else:
            evento_por_defecto = {"t" : tiempo, "e" : evento[0], "v" : {}}
            for i in range(1, len(evento)):
                evento_por_defecto["v"].setdefault(f"v{i}", evento[i])
            return evento_por_defecto