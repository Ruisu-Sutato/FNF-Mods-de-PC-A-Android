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
import random
from config.ajustes import Ajustes

class Song:
    def __init__(self):
        pass

    def comenzar(self):
        try:
            cumple = False
            while not cumple:
                url = input("Ingresa la url de la carpeta de una canción del mod.\n")
                cumple = True if url.lower() != "" else False

            archivos = File.encontrar_archivo(url, ".json")
            nombre_carpeta = Normalizacion.nombre_ultimo_archivo(url)
            archivo_eventos = False
            charts = []

            if len(archivos) == 0:
                print("No contiene archivos de canciones!")
                return

            for archivo in archivos:
                if archivo == "events.json":
                    archivo_eventos = archivo
                else :
                    charts.append(archivo)

            archivo_metadata = Json.leer(f"{url}/{charts[0]}")

            if not archivo_metadata:
                print(f"El archivo {charts[0]} no soportado o con error")
                return

            self.formato = self.identificar_formato(archivo_metadata)

            if archivo_eventos:
                archivo_eventos = Json.leer(f"{url}/{archivo_eventos}")
            else:
                eventos_alternativos = archivo_metadata["song"].get("events", []) if self.formato else archivo_metadata.get("events", [])
                archivo_eventos = {"events" : eventos_alternativos, "format" : "psych_v1"}

            dificultades = []
            speed = {}
            notas = {}
            propiedades_cancion = {"cambio" : False}
            eventos = []

            for cancion in charts:
                dificultad = cancion.replace(nombre_carpeta, "").replace(".json", "").replace("-", "")
                dificultad = dificultad if dificultad != "" else "normal"
                dificultades.append(dificultad)

                archivo_leyendo = Json.leer(f"{url}/{cancion}")
                velocidad = archivo_leyendo["song"].get("speed", 2.2) if self.formato else archivo_leyendo.get("speed", 2.2)
                speed.setdefault(dificultades[-1], velocidad)

                notes, propiedades = Instrucciones(archivo_leyendo).convertir()

                notas.setdefault(dificultades[-1], notes)

                if not propiedades_cancion["cambio"]:
                    propiedades_cancion = propiedades
                    propiedades_cancion["cambio"] = True
                eventos, evento_alt_idle = Evento(archivo_leyendo, archivo_eventos).convertir()
                propiedades_cancion.setdefault("eventos", {"alt_idle" : evento_alt_idle})


            self.crear_metadata(archivo_metadata, dificultades)
            self.crear_chart(archivo_metadata, eventos, speed, notas, propiedades_cancion)

            print("Canción convertida con exito!")
        except Exception as e:
            Logs.crear(e, __file__)
            print(e)
            return

    def identificar_formato(self, datos : dict) -> bool:
        return datos.get("format", False)

    def crear_metadata(self, datos : dict, dificultades : list):
        metadata = METADATA
        ajustes_stage = Ajustes().valor_ajustes()
        if not self.formato:
            datos = datos["song"]

        if isinstance(datos["notes"], dict):
            ratings = {k: 5 for k in datos["notes"]}
            dificultades = list(datos["notes"])
        else:
            ratings = {}
            for dificultad in dificultades:
                ratings.setdefault(dificultad, random.Random().randint(0, 20))

        album = ["volume1", "volume2", "volume3", "volume4", "expansion1", "expansion2"]
        album = album[random.Random().randint(0, len(album) -1)]

        if ajustes_stage["stages"] == "deafault":
            stage = datos.get("stage", "mainStageErect")
        elif ajustes_stage["stages"] == "random": 
            escenarios = ["limoRide", "limoRideErect", "mainStage", "mainStageErect", "mallEvil",
                            "mallXmas", "mallXmasErect", "phillyBlazin", "phillyStreets", "phillyStreetsErect", 
                            "phillyTrain", "phillyTrainErect", "school", "schoolErect", "schoolEvil", "schoolEvilErect",
                            "spookyMansion", "tankmanBattlefield", "tankmanBattlefieldErect"]
            stage = escenarios[random.Random().randint(0, len(escenarios) -1)]
        else:
            stage = ajustes_stage["stages"]
        
        metadata["songName"] = datos.get("song", "Canción")
        metadata["offsets"] = datos.get("offset", {})
        metadata["playData"]["difficulties"] = dificultades
        metadata["playData"]["characters"]["player"] = datos.get("player1", "bf")
        metadata["playData"]["characters"]["playerVocals"][0] = datos.get("player1", "bf")
        metadata["playData"]["characters"]["opponent"] = datos.get("player2", "")
        metadata["playData"]["characters"]["opponentVocals"][0] = datos.get("player2", "")
        metadata["playData"]["characters"]["girlfriend"] = datos.get("gfVersion", "")
        metadata["playData"]["stage"] = stage
        metadata["playData"]["noteStyle"] = "pixel" if datos.get("player1", "bf").endswith("pixel") else "funkin"
        metadata["playData"]["ratings"] = ratings
        metadata["playData"]["album"] = album
        metadata["timeChanges"][0]["bpm"] = datos.get("bpm", 123)

        nombre = Normalizacion.nombre_archivo_canciones(metadata['songName'] or "Canción")

        Json.guardar(f"{nombre}-metadata", metadata, f"{nombre}-Android")

    def crear_chart(self, datos : dict, eventos: dict, velocidad : dict, notes : dict, propiedades : dict):
        chart = CHART
        if not self.formato:
            datos = datos["song"]

        chart["notes"] = notes
        chart["events"] = eventos
        chart["scrollSpeed"] = velocidad
        
        nombre = Normalizacion.nombre_archivo_canciones(datos['song'] or "Canción")

        Json.guardar(f"{nombre}-chart", chart, f"{nombre}-Android")