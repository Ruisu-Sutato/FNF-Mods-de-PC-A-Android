import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from infraestructura.file_io import File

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

        if len(archivos_imagenes) < 0 or len(archivos_xml) < 0:
            return

        for i in range(0 ,len(archivos_imagenes)):
            if len(archivos_imagenes) <= i  and len(archivos_xml) <= i:
                File.copiar_archivo(f"{ruta}/{archivos_imagenes[i]}", f"Nuevo Mod/shared/images/characters")
                File.copiar_archivo(f"{ruta}/{archivos_xml[i]}", f"Nuevo Mod/shared/images/characters")


    def icon(self):
        ruta = f"{self.ruta}/images/icons"
        archivos = File.encontrar_archivo(ruta, ".png")

        if len(archivos) < 0 :
            return

        for icono in archivos:
            File.copiar_archivo(f"{ruta}/{icono}", f"Nuevo Mod/images/icons")

    def songs(self):
        ruta = f"{self.ruta}/songs"
        carpetas = File.leerCarpetas(ruta)

        if len(carpetas) < 0:
            return

        for carpeta in carpetas:
            archivos = File.encontrar_archivo(f"{ruta}/{carpeta}", ".ogg")

            for archivo in archivos:
                File.copiar_archivo(f"{ruta}/{carpeta}/{archivo}", f"Nuevo Mod/songs/{carpeta}")

    def dialogos(self):
        ruta = f"{self.ruta}/images/dialogue"

        archivos_imagenes = File.encontrar_archivo(ruta, ".png")
        archivos_xml = File.encontrar_archivo(ruta, ".xml")

        if len(archivos_imagenes) < 0 or len(archivos_xml) < 0:
            return


        for i in range(0, len(archivos_imagenes)):
            if len(archivos_imagenes) <= i  and len(archivos_xml) <= i:
                File.copiar_archivo(f"{ruta}/{archivos_imagenes[i]}", f"Nuevo Mod/images/dialogue")
                File.copiar_archivo(f"{ruta}/{archivos_xml[i]}", f"Nuevo Mod/images/dialogue")