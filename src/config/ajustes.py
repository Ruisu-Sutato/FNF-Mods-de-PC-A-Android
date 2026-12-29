from infraestructura.json_io import Json
import os

class Ajustes:
    

    def crear_archivo(self):
        archivo = {
            "stages" : "deafault" # random, alguna stage
        }

        Json.guardar("ajustes", archivo, "src/config/ajustes")

    def actualizar_ajustes_stage(self, modo : str):
        if not os.path.exists("src/config/ajustes/ajustes.json"):
            self.crear_archivo()

        archivo = Json.leer("src/config/ajustes/ajustes.json")

        archivo["stages"] = modo

        Json.guardar("ajustes", archivo, "src/config/ajustes")

    def valor_ajustes(self) -> dict:
        ajustes = Json.leer("src/config/ajustes/ajustes.json")

        if not ajustes:
            self.crear_archivo()
            self.valor_ajustes()
        else:
            return ajustes
