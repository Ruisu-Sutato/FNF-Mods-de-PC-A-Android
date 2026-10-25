import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from modelos.modelo_metadata import METADATA
from modelos.modelo_chart import CHART
from modelos.modelos_scripts import ALT_SCRIPT, ALT_NOTEKINDS
from infraestructura.json_io import Json
from infraestructura.file_io import File
from convertidores.teclas import Instrucciones
from convertidores.eventos import Evento
from utilidades.normalizacion import Normalizacion
from servicios.crear_logs import Logs

class Mod:
    def __init__(self):
        pass

    def comenzar(self):
        try:
            cumple = False
            while not cumple:
                cancionArchivo = input("Ingresa la url del archivo del mod.\n")
                cancionArchivo = Json.leer(cancionArchivo)
                cumple = cancionArchivo

            eventosArchivo = input("Ingresa la url del archivo de los eventos del mod.\n")
            eventosArchivo = Json.leer(eventosArchivo) if eventosArchivo != "" else {"events" : [], "format" : "psych_v1"}


            self.formato = self.identificar_formato(cancionArchivo)
            self.crear_metadata(cancionArchivo)
            self.crear_chart(cancionArchivo, eventosArchivo)

            print("Mod convertido con exito!")
        except Exception as e:
            Logs.crear(e, __file__)
            print(e)
            return

    def identificar_formato(self, datos : dict) -> bool:
        return datos.get("format", False)

    def crear_metadata(self, datos : dict):
        metadata = METADATA
        if not self.formato:
            datos = datos["song"]

        if isinstance(datos["notes"], dict):
            ratings = {k: 5 for k in datos["notes"]}
            dificultades = list(datos["notes"])
        else:
            ratings = {"normal" : 5}
            dificultades = ["normal"]
        
        metadata["songName"] = datos.get("song", "Canción")
        metadata["offsets"] if datos.get("offset", {}) == 0 else datos.get("offset", {})
        metadata["playData"]["difficulties"] = dificultades
        metadata["playData"]["characters"]["player"] = datos.get("player1", "bf")
        metadata["playData"]["characters"]["playerVocals"][0] = datos.get("player1", "bf")
        metadata["playData"]["characters"]["opponent"] =  datos.get("player2", "")
        metadata["playData"]["characters"]["opponentVocals"][0] = datos.get("player2", "")
        metadata["playData"]["characters"]["girlfriend"] = datos.get("gfVersion", "")
        metadata["playData"]["stage"] =  datos.get("stage", "mainStageErect")
        metadata["playData"]["noteStyle"] =  "pixel" if datos.get("player1", "bf").endswith("pixel") else "funkin"
        metadata["playData"]["ratings"] = ratings
        metadata["timeChanges"][0]["bpm"] = datos.get("bpm", 123)

        nombre = Normalizacion.nombre_archivo_canciones(metadata['songName'] or "Canción")

        Json.guardar(f"{nombre}-metadata", metadata, f"songs/{nombre}-android")

    def crear_chart(self, datos : dict, eventos: dict):
        chart = CHART
        notes, alt = Instrucciones(datos).convertir()
        eventos = Evento(datos, eventos).convertir()

        if not self.formato:
            datos = datos["song"]
        if isinstance(datos.get("notes", []), list):
            velocidad = {"normal" : datos.get("speed", 2.2)}
        else:
            velocidad = datos.get("speed", 2.2)

        if alt:
            script = ALT_SCRIPT
            player = datos.get("player2", "pareja")
            script = script.replace("NOMBRE_CLASS", Normalizacion.nombre_class(player))
            script = script.replace("NOMBRE_PERSONAJE", player)
            File.crear(f"{player}.hxc", "scripts/characters", script)
            File.crear("alt.hxc", "scripts/notekinds", ALT_NOTEKINDS)
            print(f"La cancion {datos.get('song', '(No tiene nombre)')} contiene"\
                   " notas alternativas. Se crearon los scripts para el perfecto funcionamiento del personaje.")

        chart["notes"] = notes
        chart["events"] = eventos
        chart["scrollSpeed"] = velocidad
        
        nombre = Normalizacion.nombre_archivo_canciones(datos['song'] or "Canción")

        Json.guardar(f"{nombre}-chart", chart, f"songs/{nombre}-android")