from servicios.comenzar import comenzar, cancion, semana_personalizada
from utilidades.normalizacion import Normalizacion

print(" Bienvenido ".center(38, "-"))
print("opciones:\nConvertir - Convierte un mod a android\nCanción - Convierte una canción a android\n" \
"Semana Personalizada - Crea tu propia semana")
print("-" * 38)

while True:
    opcion = Normalizacion.opciones_usuario(input("Elige una opcion: "))
    if opcion == "convertir":
        comenzar()
    elif opcion == "cancion":
        cancion()
    elif opcion == "semana personalizada":
        semana_personalizada()
    else:
        print("Opcion no valida.")