import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from infraestructura.file_io import File
from infraestructura.json_io import Json

class Copiar_archivos_mod:
    def __init__(self, ruta):
        self.ruta = ruta

    def copiar_todo(self):
        print("\033[94mCopiando archivos importantes!\033[0m")
        self.personajes()
        self.icon()
        self.songs()
        self.dialogos()
        print("\033[94mArchivos copiados!\033[0m")


    def personajes(self):
        ruta = f"{self.ruta}/images/characters"
        archivos_imagenes = File.encontrar_archivo(ruta, ".png")
        archivos_xml = File.encontrar_archivo(ruta, ".xml")


        if len(archivos_imagenes) == 0 or len(archivos_xml) == 0:
            return

        for i in range(0 ,len(archivos_imagenes)):
            File.copiar_archivo(f"{ruta}/{archivos_imagenes[i]}", f"Nuevo Mod/shared/images/characters")

        for i in range(0 ,len(archivos_xml)):
            File.copiar_archivo(f"{ruta}/{archivos_xml[i]}", f"Nuevo Mod/shared/images/characters")


    def icon(self):
        ruta = f"{self.ruta}/images/icons"
        archivos = File.encontrar_archivo(ruta, ".png")

        if len(archivos) == 0 :
            return

        for icono in archivos:
            File.copiar_archivo(f"{ruta}/{icono}", f"Nuevo Mod/images/icons")
            if not icono.lower().startswith("icon-") and not Path.exists(f"Nuevo Mod/images/icons/icon-{icono}"):
                File.renombrar(f"Nuevo Mod/images/icons/{icono}", f"Nuevo Mod/images/icons/icon-{icono}")

    def songs(self):
        ruta = f"{self.ruta}/songs"
        carpetas = File.leerCarpetas(ruta)

        if len(carpetas) == 0:
            return

        for carpeta in carpetas:
            archivos = File.encontrar_archivo(f"{ruta}/{carpeta}", ".ogg")
            metadata = Json.leer(f"Nuevo Mod/data/songs/{carpeta}/{carpeta}-metadata.json")
            nombres = [metadata["playData"]["characters"]["opponentVocals"][0], metadata["playData"]["characters"]["playerVocals"][0]]

            if isinstance(nombres[0], str) and isinstance(nombres[1], str):
                continue
            
            for archivo in archivos:
                File.copiar_archivo(f"{ruta}/{carpeta}/{archivo}", f"Nuevo Mod/songs/{carpeta}")
                if archivo.lower().endswith("opponent.ogg") and not Path.exists(f"Nuevo Mod/songs/{carpeta}/Voices-{nombres[0]}.ogg"):
                    File.renombrar(f"Nuevo Mod/songs/{carpeta}/{archivo}", f"Nuevo Mod/songs/{carpeta}/Voices-{nombres[0]}.ogg")

                if archivo.lower().endswith("player.ogg") and not Path.exists(f"Nuevo Mod/songs/{carpeta}/Voices-{nombres[1]}.ogg"):
                    File.renombrar(f"Nuevo Mod/songs/{carpeta}/{archivo}", f"Nuevo Mod/songs/{carpeta}/Voices-{nombres[1]}.ogg")
                

    def dialogos(self):
        ruta = f"{self.ruta}/images/dialogue"

        archivos_imagenes = File.encontrar_archivo(ruta, ".png")
        archivos_xml = File.encontrar_archivo(ruta, ".xml")

        if len(archivos_imagenes) == 0 or len(archivos_xml) == 0:
            return


        for i in range(0, len(archivos_imagenes)):
            File.copiar_archivo(f"{ruta}/{archivos_imagenes[i]}", f"Nuevo Mod/images/dialogue")

        for i in range(0, len(archivos_xml)):
            File.copiar_archivo(f"{ruta}/{archivos_xml[i]}", f"Nuevo Mod/images/dialogue")