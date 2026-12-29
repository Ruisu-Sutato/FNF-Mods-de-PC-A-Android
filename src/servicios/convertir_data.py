from modelos.modelo_metadata import METADATA
from modelos.modelo_chart import CHART
from modelos.modelo_dialogos import DIALOGOS
from modelos.modelos_scripts import ALT_SCRIPT, ALT_NOTEKINDS, CASE_ALT, EVENTO_ALT_IDLE, CASE_GF_SING_PLAYER
from modelos.modelos_scripts import CASE_GF_SING, FUNCION_ONNOTEMISS, FUNCION_ONNOTEMISS_PLAYER
from modelos.modelo_merge import PLAYER_MERGE
from infraestructura.json_io import Json
from infraestructura.file_io import File
from convertidores.teclas import Instrucciones
from convertidores.eventos import Evento
from convertidores.dialogos import Dialogos
from utilidades.normalizacion import Normalizacion
from config.ajustes import Ajustes
from servicios.crear_logs import Logs
from pathlib import Path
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
                    print(f"\033[31mEl directorio {carpeta} no contiene archivos.\033[0m")
                    return
                
                canciones = []
                url_eventos = False
                url_dialogos = False

                for archivo in archivos:
                    if archivo.startswith(carpeta):
                        canciones.append(archivo)
                    elif archivo == "events.json":
                        url_eventos = archivo
                    elif archivo == "dialogue.json":
                        url_dialogos = archivo

                print(f"Convirtiendo la canción {carpeta}.")
                archivo_metadata = Json.leer(f"{ruta}/data/{carpeta}/{canciones[0]}")

                if not archivo_metadata:
                    print(f"El archivo {canciones[0]} no soportado o con error")
                    return

                self.formato = self.identificar_formato(archivo_metadata)

                if url_eventos:
                    archivo_eventos = Json.leer(f"{ruta}/data/{carpeta}/{url_eventos}")
                elif archivo_metadata:
                    eventos_alternativos = archivo_metadata.get("events", []) if self.formato else archivo_metadata["song"].get("events", [])
                    archivo_eventos = {"events" : eventos_alternativos, "format" : "psych_v1"}


                dificultades = []
                velocidad = {}
                notas = {}
                propiedades_cancion = {
                "player" : {"sing_alt" : False},
                "oponente" :{"sing_alt" : False},
                "gf_sing" : {"sing" : False, "sing_alt" : False}
                }
                for cancion in canciones:
                    dificultad = cancion.replace(carpeta, "").replace(".json", "").replace("-", "")
                    if dificultad == "":
                        dificultades.append("normal")
                    else:
                        dificultades.append(dificultad)

                    archivo_leyendo = Json.leer(f"{ruta}/data/{carpeta}/{cancion}")

                    if not self.formato:
                        speed = archivo_leyendo["song"].get("speed", 2.2)
                    else:
                        speed = archivo_leyendo.get("speed", 2.2)

                    velocidad.setdefault(dificultades[-1], speed)
                    
               
                    notes, propiedades = Instrucciones(archivo_leyendo).convertir()

                    if not propiedades_cancion["player"]["sing_alt"]:
                        propiedades_cancion["player"]["sing_alt"] = propiedades["player"]["sing_alt"]

                    if not propiedades_cancion["oponente"]["sing_alt"]:
                        propiedades_cancion["oponente"]["sing_alt"] = propiedades["oponente"]["sing_alt"]

                    if not propiedades_cancion["gf_sing"]["sing_alt"]:
                        propiedades_cancion["gf_sing"]["sing_alt"] = propiedades["gf_sing"]["sing_alt"]

                    if not propiedades_cancion["gf_sing"]["sing"]:
                        propiedades_cancion["gf_sing"]["sing"] = propiedades["gf_sing"]["sing"]
                    
                    for dif in dificultades:
                        notas.setdefault(dif, notes)
                    eventos, evento_alt_idle = Evento(archivo_leyendo, archivo_eventos).convertir()
                    propiedades_cancion["eventos"] = {"alt_idle" : evento_alt_idle}

                self.crear_metadata(archivo_metadata, dificultades)
                self.crear_chart(archivo_metadata, eventos, velocidad, notas, propiedades_cancion)
                print(f"Canción {carpeta} convertida con exito!")

                if url_dialogos:
                    print(f"Convirtiendo dialogos de la cancion {carpeta}")
                    contenido = Dialogos.convertir(Json.leer(f"{ruta}/data/{carpeta}/{url_dialogos}"))
                    dialogos_modelo = DIALOGOS
                    dialogos_modelo["dialogue"] = contenido
                    Json.guardar(carpeta, dialogos_modelo, f"Nuevo Mod/data/dialogue/conversations")
                    print(f"Dialogos de la canción {carpeta} convertida con exito!")

            print("\033[94mTodas las canciones fueron convertidas con exito!\033[0m")
                    
        except Exception as e:
            Logs.crear(e, __file__)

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
        metadata["playData"]["characters"]["opponent"] =  datos.get("player2", "")
        metadata["playData"]["characters"]["opponentVocals"][0] = datos.get("player2", "")
        metadata["playData"]["characters"]["girlfriend"] = datos.get("gfVersion", "")
        metadata["playData"]["stage"] = stage
        metadata["playData"]["noteStyle"] = "pixel" if datos.get("player1", "bf").endswith("pixel") else "funkin"
        metadata["playData"]["ratings"] = ratings
        metadata["playData"]["album"] = album
        metadata["timeChanges"][0]["bpm"] = datos.get("bpm", 123)

        player = metadata["playData"]["characters"]["player"].lower()
        if player.startswith("pico") or player.endswith("pico"):
            self.merge_pico(player)

        nombre = Normalizacion.nombre_archivo_canciones(metadata['songName'] or "Canción")

        Json.guardar(f"{nombre}-metadata", metadata, f"Nuevo Mod/data/songs/{nombre}")
    
    def crear_chart(self, datos : dict, eventos: dict, velocidad : dict, notes : dict, propiedades : dict):
        chart = CHART
        if not self.formato:
            datos = datos["song"]

        self.crear_script(propiedades, datos.get("player1", False), datos.get("player2", False), datos.get("gfVersion", False))

        chart["notes"] = notes
        chart["events"] = eventos
        chart["scrollSpeed"] = velocidad
        
        nombre = Normalizacion.nombre_archivo_canciones(datos['song'] or "Canción")

        Json.guardar(f"{nombre}-chart", chart, f"Nuevo Mod/data/songs/{nombre}")

    def crear_script(self, propiedades = dict(), player = str, oponente = str, gf = str):
        if player:
            script_player = ALT_SCRIPT

            if propiedades["player"]["sing_alt"]:
                script_player = script_player.replace("// CASE_REMPLAZA", CASE_ALT.replace("/*!*/", "!"))

            if propiedades["gf_sing"]["sing"]:
                script_player = script_player.replace("// CASE_REMPLAZA", CASE_GF_SING_PLAYER)
                script_player = script_player.replace("// FUNCTION_REMPLAZA", FUNCION_ONNOTEMISS_PLAYER)

            if propiedades["player"]["sing_alt"] or propiedades["gf_sing"]["sing"]:
                script_player = script_player.replace("NOMBRE_CLASS", Normalizacion.nombre_class(player))
                script_player = script_player.replace("NOMBRE_PERSONAJE", player)
                File.crear(f"{player}.hxc", "Nuevo Mod/scripts/characters", script_player)
                print(f"\033[33m Se crearon los scripts para el perfecto funcionamiento del personaje {player}.\033[0m")

        if propiedades["oponente"]["sing_alt"] and oponente:
            script_oponente = ALT_SCRIPT
            script_oponente = script_oponente.replace("// CASE_REMPLAZA", CASE_ALT.replace("/*!*/", ""))

            script_oponente = script_oponente.replace("NOMBRE_CLASS", Normalizacion.nombre_class(oponente))
            script_oponente = script_oponente.replace("NOMBRE_PERSONAJE", oponente)
            File.crear(f"{oponente}.hxc", "Nuevo Mod/scripts/characters", script_oponente)
            print(f"\033[33m Se crearon los scripts para el perfecto funcionamiento del personaje {oponente}.\033[0m")


        if gf:
            script_gf = ALT_SCRIPT
            if propiedades["gf_sing"]["sing"]:
                script_gf = script_gf.replace("// CASE_REMPLAZA", CASE_GF_SING)
                script_gf = script_gf.replace("// FUNCTION_REMPLAZA", FUNCION_ONNOTEMISS)
                File.crear("gf_sing.hxc", "Nuevo Mod/scripts/notekinds", ALT_NOTEKINDS.replace("alt", "gf_sing"))

            elif propiedades["gf_sing"]["sing"] and propiedades["gf_sing"]["sing_alt"]:
                script_gf = script_gf.replace("// CASE_REMPLAZA", CASE_ALT.replace("if (/*!*/event.note.mustPress) return;", ""))
                script_gf = script_gf.replace("// CASE_REMPLAZA", CASE_ALT.replace("alt", "alt_gf"))

            if propiedades["gf_sing"]["sing"] or (propiedades["gf_sing"]["sing"] and propiedades["gf_sing"]["sing_alt"]):
                script_gf = script_gf.replace("NOMBRE_CLASS", Normalizacion.nombre_class(gf))
                script_gf = script_gf.replace("NOMBRE_PERSONAJE", gf)
                File.crear(f"{gf}.hxc", "Nuevo Mod/scripts/characters", script_gf)
                print(f"\033[33m Se crearon los scripts para el perfecto funcionamiento del personaje {gf}.\033[0m")

        if propiedades["eventos"]["alt_idle"]:
            File.crear("eventoAltIdle.hxc", "Nuevo Mod/scripts/events", EVENTO_ALT_IDLE)
            print(f"\033[33m Se crearon el script para el perfecto funcionamiento de las animaciónes de idle alt!.\033[0m")

        if propiedades["player"]["sing_alt"] or propiedades["oponente"]["sing_alt"] or propiedades["gf_sing"]["sing_alt"]:
            File.crear("alt.hxc", "Nuevo Mod/scripts/notekinds", ALT_NOTEKINDS)

    def merge_pico(self, player = str):
        if Path.exists("Nuevo Mod/_merge/data/players/pico.json"):
            pico = Json.leer("Nuevo Mod/_merge/data/players/pico.json")
        else:
            pico = []

        merge = PLAYER_MERGE

        existe = False
        for versiones in pico:
            if versiones["value"] == player:
                existe = True

        if not existe:
            merge["value"] = player
            pico.append(merge)
            Json.guardar("pico", pico, "Nuevo Mod/_merge/data/players")
            print(f"La canción se visualizara en el freeplay de Pico.")

"""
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
"""