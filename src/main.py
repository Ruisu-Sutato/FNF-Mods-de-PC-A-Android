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