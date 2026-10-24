import json
import os
from typing import Optional
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from servicios.crear_logs import Logs

class Json:
    def leer(url : str)-> dict | False:
        try:
            if url.lstrip() == "" : return False
            with open(f"src/{url}", "r", encoding="utf-8") as f:
                datos = json.load(f)
                return datos
        except FileNotFoundError:
            print("No se encontró el archivo.")
            return False
        except json.JSONDecodeError as e:
            Logs.crear(f"Json Inválido {e}", __file__)
            return False
        except Exception as e:
            Logs.crear(e, __file__)
            return False

    def guardar(nombre : str, archivo : dict, url : str):
        try:
            if not os.path.exists(url):
                os.makedirs(url)
            with open(f"{url}/{nombre}.json", "w", encoding="utf-8") as f:
                json.dump(archivo, f, indent=4)
        except json.JSONDecodeError as e:
            Logs.crear(f"Json Inválido {e}", __file__)
            return False
        except Exception as e:
            Logs.crear(e, __file__)
            return False