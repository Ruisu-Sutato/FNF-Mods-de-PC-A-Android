# FNF-Mods-de-PC-A-Android
Un día por accidente descargué un mod de PC para mi teléfono, así que programé esto para poder jugarlo.

## Qué hace este programa?
Este programa convierte los archivos json de las canciones, los personajes y diálogos a un formato que soporta el FNF de Android (V-slice). Por ahora soporta dos versiones de archivos de los mods de PC Psych Engine v0.7.3 y v1.0.0

## Cómo funciona?
Este programa funciona de una manera muy simple, solo nececita que ingreses la direción de la carpeta principal del mod y el programa hará lo demás.

Por ahora solo soporta los formatos Psych Engine v0.7.3 y v1.0.0

## Requisitos
* **Pyrhon 3:**
    * **Url de descarga** https//ahora no la se jjj

## Cómo instalar el mod convertido?
Para instalar este mod simplemente tienes que mover los archivos a la dirección siguiente en tu teléfono : Android/data/me.funkin.fnf/files/mods.

## Comparación

**PC:**
![PC](src/docs/img/mod-pc.jpg)
**Android:**
![Android](src/docs/img/mod-android.jpg)

**Advertencia**
* El convertidor no convierte las stages la que se muestra en la versión de Android es una adaptación creada por mi.

## Errores Comunes
| Error | Motivo | Solución |
|-------|--------|----------|
|No se muestra las canciónes.| El mod no contiene semanas (week). | Crea una utilizando el comando semana personalizada y ingresa el nombre de la canción o la carpeta en que esten contenidos los archivos. |
| Stage no encontrada. | El convertidor no convierte las stages debido a que se crean con lua. | Configura el convertidor para que muestre una stage por defecto en todas las canciónes. |
| No se muestra el personaje. | Puede que el nombre del arhivo del personaje sea diferente al del archivo metadata de la canción o que el personaje no exista o su archivo tenga errores. | Renombra el personaje o cambia el parametro de player para que coincida. |
| Icono se visualiza parcialmente. | Esto puede ocurrir por que el icono se considera pixel cuando no lo es (Este error ocurre en los personajes pixel). | Cambia el parametro del healthIcon isPixel a "false" del personaje.
| El icono no se visualiza. | Puede que el personaje no cuente con un icono. | Sin solución. |

**Si tienes un error que no se encuentra en esta lista por favor reportalo al desarrollador.**

## Objetivos y Mejoras
**Creación de UI:**

* Próximamente se creara una UI bonita y facil de usar para el usuario (Esto ocurrira cuando el convertidor sea compatible con todos los formatos de motores de FNF).

**Compatibilidad:**

* Completa Compatibilidad con todos los formatos de motores de FNf

## Créditos
### Friday Night Funkin'
Friday Night Funkin' es propiedad intelectual de **The Funkin' Crew Inc.** (ninjamuffin99, PhanthomArcade, kawaisprite y evilsk8r).
*   **Sitio oficial** : https://funkin.me
*   **Repositorio del motor**: https://github.com/FunkinCrew/Funkin
* **Playstore**: https//ahora no la se jjj
* **Itcho**: https//ahora no la se jjj

Esta herramienta no está afiliada, respaldada ni patrocinada por The Funkin' Crew Inc. 

### Mods mencionados
Las capturas de pantalla mostradas en este proyecto son de derecho intelectual de los creadores de los mods.
* **Friday Night Funkin': Vs. Sun - Pico Fangirl**
    * **Creado por**: BiroxStac (Director, Artista Principal), AycaJR (Co-Director, Artista) y CabbyTheCat (Animador, Director):
    *  **Enlace oficial**: https://gamebanana.com/mods/467421 
