from servicios.comenzar import comenzar, cancion, semana_personalizada, xml_personaje, ajustes_fun
from utilidades.normalizacion import Normalizacion
from servicios.convertir_personaje_xml import Personje_xml

print(" Bienvenido ".center(38, "-"))
print("opciones:\nConvertir - Convierte un mod a android\nCanción - Convierte una canción a android\n" \
"Semana Personalizada - Crea tu propia semana\nXml - Crea archivos de personajes mediante su archivo xml.\n" \
"Ajustes - Ajustes del programa.")
print("-" * 38)

while True:
    opcion = Normalizacion.opciones_usuario(input("Elige una opcion: "))
    if opcion == "convertir":
        comenzar()
    elif opcion == "cancion":
        cancion()
    elif opcion == "semana personalizada":
        semana_personalizada()
    elif opcion == "xml":
        xml_personaje()
    elif opcion == "ajustes":
        ajustes_fun()
    else:
        print("Opcion no valida.")