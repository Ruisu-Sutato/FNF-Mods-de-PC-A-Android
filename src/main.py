from servicios.convertir_mod import Mod
from servicios.convertir_semana import Semana
from servicios.convertir_dialogos import Convertir_dialogos
from servicios.convertir_personajes import Convertir_personaje
from servicios.crear_estructura import Estructura_mod
from servicios.convertir_speakers import Convertir_speakers
from utilidades.normalizacion import Normalizacion

print(" Bienvenido ".center(63, "-"))
print("opciones:\nConvertir - Convierte una cancion y sus eventos a una metadata y un chart." \
"\nSemana - Convierte una semana a Android" \
"\nDiálogos - Convierte los archivos de diálogos a Android" \
"\nPersonaje - Convierte un personaje a Android" \
"\nEstructura - Genera el formato de carpetas de un mod de android y gurda los archivos convertidos en ellas." \
"\nSpeaker - Convierte los speaker a android.")
print("-" * 63)

while True:
    opcion = Normalizacion.opciones_usuario(input("Elige una opcion: "))
    if opcion == "convertir":
        Mod().comenzar()
    elif opcion == "semana":
        Semana.comenzar()
    elif opcion == "dialogos":
        Convertir_dialogos.comenzar()
    elif opcion == "personaje":
        Convertir_personaje.comenzar()
    elif opcion == "estructura":
        Estructura_mod.crear()
    elif opcion == "speaker":
        Convertir_speakers.comenzar()
    else:
        print("Opcion no valida.")
#test/a-new-friend.json
#test/written-in-roses-hard.json contiene alt animaciones
#test/eventsB.json
#test/weekb.json
#test/dialogue.json
#test/bf-hatingsim.json
#test/pixelbf.json