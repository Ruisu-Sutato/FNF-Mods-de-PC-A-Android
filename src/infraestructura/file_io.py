import os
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

"""sistema = File.leerCarpetas("src/test/data")
for carpeta in sistema:
    print(carpeta)
    for archivo in File.encontrar_archivo(f"src/test/data/{carpeta}", ".json"):
        print(f"----{archivo}")"""

