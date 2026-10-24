from typing import Optional
class Dialogos:
    def convertir(datos : dict) -> list:
        dialogos = []
        for dialogo in datos.get("dialogue", []):
            dialogos.append({
            "speaker" : dialogo.get('portrait', 'bf-pixel'),
            "speakerAnimation" : dialogo.get('expression', 'neutral'),
            "box" : "roses",
            "boxAnimation": "idle",
            "text": [dialogo.get("text", "...")]
            }) 
        return dialogos