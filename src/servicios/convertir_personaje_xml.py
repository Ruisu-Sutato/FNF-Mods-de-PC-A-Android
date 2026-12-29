from infraestructura.xml_io import Xml
from infraestructura.json_io import Json
from infraestructura.file_io import File
from modelos.modelo_personaje import NPC
from utilidades.normalizacion import Normalizacion

class Personje_xml:

    def convertir(sself, archivo : str):
        archivo_xml = Xml.leer(archivo)

        animaciones = []

        if not archivo_xml:
            return

        for sub in archivo_xml.findall("SubTexture"):
            name = sub.get("name")

            if name[-4:].isdigit():
                prefijo = name[:-4]
                if len(animaciones) == 0:
                    animaciones.append(prefijo)
                elif prefijo != animaciones[-1]:
                    animaciones.append(prefijo)

        animaciones_personaje = []

        for animacion in animaciones:
            if animacion.lower().endswith("down miss"):
                animaciones_personaje.append({"name": "singDOWNmiss", "prefix": animacion})
            elif animacion.lower().endswith("left miss"):
                animaciones_personaje.append({"name": "singLEFTmiss", "prefix": animacion})
            elif animacion.lower().endswith("right miss"):
                animaciones_personaje.append({"name": "singRIGHTmiss", "prefix": animacion})
            elif animacion.lower().endswith("up miss"):
                animaciones_personaje.append({"name": "singUPmiss", "prefix": animacion})
            elif animacion.lower().endswith("down"):
                animaciones_personaje.append({"name": "singDOWN", "prefix": animacion})
            elif animacion.lower().endswith("left"):
                animaciones_personaje.append({"name": "singLEFT", "prefix": animacion})
            elif animacion.lower().endswith("right"):
                animaciones_personaje.append({"name": "singRIGHT", "prefix": animacion})
            elif animacion.lower().endswith("up"):
                animaciones_personaje.append({"name": "singUP", "prefix": animacion})
            elif animacion.lower().endswith("idle dance") or animacion.lower().endswith("idle") or animacion.lower().endswith("dancing beat"):
                animaciones_personaje.append({"name": "idle", "prefix": animacion})
            elif animacion.lower().endswith("firstdeath"):
                animaciones_personaje.append({"name": "firstDeath", "prefix": animacion})
            elif animacion.lower().endswith("deathloop"):
                animaciones_personaje.append({"name": "deathLoop", "prefix": animacion})
            elif animacion.lower().endswith("deathconfirm"):
                animaciones_personaje.append({"name": "deathConfirm", "prefix": animacion})
            elif animacion.lower().endswith("cheer"):
                animaciones_personaje.append({"name": "combo50", "prefix": animacion})
                animaciones_personaje.append({"name": "cheer", "prefix": animacion})
            elif animacion.lower().endswith("sad"):
                animaciones_personaje.append({"name": "drop70", "prefix": animacion})
            else:
                animaciones_personaje.append({"name": animacion, "prefix": animacion})

        ultimo_archivo = Normalizacion.nombre_ultimo_archivo(archivo)
        
        personaje = NPC
        personaje["name"] = ultimo_archivo.replace(".xml", "")
        personaje["singTime"] = 4
        personaje["scale"] = 1
        personaje["flipX"] = False
        personaje["assetPath"] = f"characters/{ultimo_archivo.replace(".xml", "")}"
        personaje["healthIcon"]["id"] = ultimo_archivo.replace(".xml", "").lower()
        personaje["animations"] = animaciones_personaje

        Json.guardar(ultimo_archivo.replace(".xml", ""), personaje, "Personajes XML")
        print("Personaje convertido con exito!")


    def comenzar(self):
        cumple = False
        while not cumple:
            url = input("Ingresa la url de la carpeta que contiene los archivos xml de los personajes.\n")
            cumple = True if url.strip() != "" else False

        archivos = File.encontrar_archivo(url, ".xml")

        if len(archivos) == 0:
            print("La carpeta no tiene personajes!")
            return
        for archivo in archivos:
            self.convertir(f"{url}/{archivo}")