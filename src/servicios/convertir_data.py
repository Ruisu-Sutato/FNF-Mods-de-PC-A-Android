import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from modelos.modelo_metadata import METADATA
from modelos.modelo_chart import CHART
from modelos.modelo_dialogos import DIALOGOS
from modelos.modelos_scripts import ALT_SCRIPT, ALT_NOTEKINDS
from infraestructura.json_io import Json
from infraestructura.file_io import File
from convertidores.teclas import Instrucciones
from convertidores.eventos import Evento
from convertidores.dialogos import Dialogos
from utilidades.normalizacion import Normalizacion
from servicios.crear_logs import Logs
import random

class Data:
    def __init__(self):
        pass

    def comenzar(self, ruta : str):
        try:
            carpetas = File.leerCarpetas(f"{ruta}/data")
            if len(carpetas) == 0:
                print("\033[31mNO CONTIENE CANCIONES!\033[0m")
                return

            print("\033[94mConvirtiendo las instrucciones de las canciones.\033[0m")
            for carpeta in carpetas:
                archivos = File.encontrar_archivo(f"{ruta}/data/{carpeta}", ".json")
                if len(archivos) == 0:
                    print("\033El directorio no contiene archivos.\033[0m")
                    return
                
                canciones = []
                url_evetos = False
                url_dialogos = False

                for archivo in archivos:
                    if archivo.startswith(carpeta):
                        canciones.append(archivo)
                    elif archivo == "events.json":
                        url_evetos = archivo
                    elif archivo == "dialogue.json":
                        url_dialogos = archivo


                archivo_metadata = Json.leer(f"{ruta}/data/{carpeta}/{canciones[0]}")

                self.formato = self.identificar_formato(Json.leer(f"{ruta}/data/{carpeta}/{canciones[0]}"))

                if url_evetos:
                    archivo_eventos = Json.leer(f"{ruta}/data/{carpeta}/{url_evetos}")
                else:
                    eventos_alternativos = archivo_metadata["events"] if self.formato else archivo_metadata["song"]["events"]
                    archivo_eventos = {"events" : eventos_alternativos, "format" : "psych_v1"}
                
                if not self.formato:
                    speed = archivo_metadata["song"].get("speed", 2.2)
                else:
                    speed = archivo_metadata.get("speed", 2.2)

                dificultades = []
                velocidad = {}
                notas = {}
                contine_alt = False
                for cancion in canciones:
                    dificultad = cancion.replace(carpeta, "").replace(".json", "").replace("-", "")
                    if dificultad == "":
                        dificultades.append("normal")
                    else:
                        dificultades.append(dificultad)
                    velocidad.setdefault(dificultades[-1], speed)
               
                    notes, alt = Instrucciones(Json.leer(f"{ruta}/data/{carpeta}/{cancion}")).convertir()
                    if alt and not contine_alt:
                        contine_alt = True
                    for dif in dificultades:
                        notas.setdefault(dif, notes)
                    eventos = Evento(Json.leer(f"{ruta}/data/{carpeta}/{cancion}"), archivo_eventos).convertir()


                self.crear_metadata(archivo_metadata, dificultades)
                self.crear_chart(archivo_metadata, eventos, velocidad, notas, contine_alt)

                if url_dialogos:
                    contenido = Dialogos.convertir(Json.leer(f"{ruta}/data/{carpeta}/{url_dialogos}"))
                    dialogos_modelo = DIALOGOS
                    dialogos_modelo["dialogue"] = contenido
                    Json.guardar(carpeta, dialogos_modelo, f"Nuevo Mod/data/dialogue/conversations")

            print("\033[94mTodas las canciones fueron convertidas con exito!\033[0m")
                    
        except Exception as e:
            Logs.crear(e, __file__)

    def identificar_formato(self, datos : dict) -> bool:
        return True if datos.get("format", False) else False

    def crear_metadata(self, datos : dict, dificultades : list):
        metadata = METADATA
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
        metadata["playData"]["album"] = album
        metadata["timeChanges"][0]["bpm"] = datos.get("bpm", 123)

        nombre = Normalizacion.nombre_archivo_canciones(metadata['songName'] or "Canción")

        Json.guardar(f"{nombre}-metadata", metadata, f"Nuevo Mod/data/songs/{nombre}")
    
    def crear_chart(self, datos : dict, eventos: dict, velocidad : dict, notes : dict, alt : bool):
        chart = CHART
        if not self.formato:
            datos = datos["song"]


        if alt:
            script = ALT_SCRIPT
            player = datos.get("player2", "pareja")
            script = script.replace("NOMBRE_CLASS", Normalizacion.nombre_class(player))
            script = script.replace("NOMBRE_PERSONAJE", player)
            File.crear(f"{player}.hxc", "Nuevo Mod/scripts/characters", script)
            File.crear("alt.hxc", "Nuevo Mod/scripts/notekinds", ALT_NOTEKINDS)
            print(f"\033[33mLa cancion {datos.get('song', '(No tiene nombre)')} contiene"\
                    " notas alternativas. Se crearon los scripts para el perfecto funcionamiento del personaje.\033[0m")

        chart["notes"] = notes
        chart["events"] = eventos
        chart["scrollSpeed"] = velocidad
        
        nombre = Normalizacion.nombre_archivo_canciones(datos['song'] or "Canción")

        Json.guardar(f"{nombre}-chart", chart, f"Nuevo Mod/data/songs/{nombre}")