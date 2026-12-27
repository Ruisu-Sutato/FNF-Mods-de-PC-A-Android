import time
from infraestructura.file_io import File
class Logs:
    def crear(error, direcion):
        tiempo = time.localtime()
        texto = f"Error : {error} Dirección : {direcion} Hora : {tiempo.tm_hour}:{tiempo.tm_min}:{tiempo.tm_sec}"\
        f" Fecha : {tiempo.tm_mday}-{tiempo.tm_mon}-{tiempo.tm_year}"
        nombre = f"error {tiempo.tm_hour}-{tiempo.tm_min}-{tiempo.tm_sec}-{tiempo.tm_mday}-{tiempo.tm_mon}-{tiempo.tm_year}.log"
        print(f"Ha ocurido un error {error}")
        File.crear(nombre ,"src/logs", texto)
