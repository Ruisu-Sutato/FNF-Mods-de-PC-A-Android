import time
import os
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent))
from infraestructura.file_io import File
class Logs:
    def crear(error, direcion):
        tiempo = time.localtime()
        print(error)
        texto = f"Error : {error} Dirección : {direcion} Hora : {tiempo.tm_hour}:{tiempo.tm_min}:{tiempo.tm_sec}"\
        f" Fecha : {tiempo.tm_mday}-{tiempo.tm_mon}-{tiempo.tm_year}"
        nombre = f"error {tiempo.tm_hour}-{tiempo.tm_min}-{tiempo.tm_sec}-{tiempo.tm_mday}-{tiempo.tm_mon}-{tiempo.tm_year}.log"
        File.crear(nombre ,"src/logs", texto)
