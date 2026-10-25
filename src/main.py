from servicios.comenzar import comenzar
from utilidades.normalizacion import Normalizacion

print(" Bienvenido ".center(38, "-"))
print("opciones:\nConvertir - Convierte un mod a android")
print("-" * 38)

while True:
    opcion = Normalizacion.opciones_usuario(input("Elige una opcion: "))
    if opcion == "convertir":
        comenzar()
    else:
        print("Opcion no valida.")
#test/a-new-friend.json
#test/written-in-roses-hard.json contiene alt animaciones
#test/eventsB.json
#test/weekb.json
#test/dialogue.json
#test/bf-hatingsim.json
#test/pixelbf.json