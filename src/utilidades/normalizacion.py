from typing import Optional
class Normalizacion:
    def nombre_archivo_canciones(texto : str)-> str :
        return texto.lower().lstrip().replace(" ", "-")

    def opciones_usuario(texto : str)-> str:
        return texto.lower().lstrip().replace("á", "a").replace("ó", "o")

    def nombre_personajes(texto : str)-> str:
        textos = texto.split("-")
        textos = list(map(lambda x: x.capitalize(), textos))
        if len(textos) > 1 : textos[-1] = f"({textos[-1]})"
        textoR = ""
        for text in textos:
            textoR += f" {text}"

        return textoR.lstrip()

    def nombre_ultimo_archivo(texto : str)-> str:
        texto = texto.split("/")
        return texto[-1].replace(".json", "")

    def nombre_class(texto : str)-> str:
        return texto.replace("-", " ").capitalize().replace(" ", "")