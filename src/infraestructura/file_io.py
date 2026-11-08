import os
import shutil
from pathlib import Path
class File:
    def crear(nombre : str, url : str, contenido : str):
        if not os.path.exists(url):
            os.makedirs(url)
        with open(f"{url}/{nombre}", "w", encoding="utf-8") as f:
            f.write(contenido)

    def leerCarpetas(ruta : str):
        carpetas = []
        for archivos in os.walk(ruta):
            for archivo in archivos[1]:
                if not archivo.endswith(".") and not archivo.endswith("__"):
                    carpetas.append(archivo)
        return carpetas

    def encontrar_archivo(ruta : str, extension : str):
        archivos_return = []
        for archivos in os.walk(ruta):
            for archivo in archivos:
                for dir in archivo:
                    if dir.endswith(extension):
                        archivos_return.append(dir)
        return archivos_return

    def copiar_archivo(ruta : str, nueva_ruta : str):
        try:
            if not os.path.exists(nueva_ruta):
                os.makedirs(nueva_ruta)
            shutil.copy2(ruta, nueva_ruta)
        except FileNotFoundError:
            print("El archivo no existe")
        except PermissionError:
            print("Sin permisos.")
        except Exception as e:
            print(e)

    def renombrar(ruta : str, nuevo_nombre : str):
        Path(ruta).rename(nuevo_nombre)

