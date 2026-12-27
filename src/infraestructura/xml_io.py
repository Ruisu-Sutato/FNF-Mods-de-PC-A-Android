import typing
import xml.etree.ElementTree as ET
from servicios.crear_logs import Logs
class Xml:

    def leer(url : str):
        try:
            if url.lstrip() == "": return False
            tree = ET.parse(url)
            root = tree.getroot()
            return root
        except FileNotFoundError:
            print("No se encontró el archivo.")
            return False
        except Exception as e:
            Logs.crear(e, __file__)
            return False