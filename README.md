# FNF-Mods-de-PC-A-Android
Un día por accidente descargué un mod de PC para mi teléfono, así que programé esto para poder jugarlo.

## Qué hace este programa?
Este programa convierte los archivos JSON de las canciones, los personajes y diálogos a un formato que soporta el FNF de Android (V-Slice) y tambien crea una estructura de carpetas con los archivos de imagenes y audio correspondientes del mod. Por ahora soporta dos versiones de archivos de los mods de PC Psych Engine v0.7.3 y v1.0.0

## Requisitos
* **Python 3:**
    * **URL de descarga** : https://www.python.org/downloads/

## Cómo se usa?
Por ahora no cuenta con una interfaz así que necesita que se ejecute en un compilador. Puedes utilizar el de Python o uno externo como VSCode.

**Pasos para su ejecución**
* 1- Abre la terminal en la carpeta src del proyecto.
* 2- Ejecuta: 
```bash
python main.py
```

## Cómo funciona?
Este programa funciona de una manera muy simple.

**Sus comandos son:**
| Nombre | Descripción | Parametros | Resultado |
|--------|-------------|------------|-----------|
| Convertir | Convierte todo un mod a V-Slice | URL de la carpeta principal del mod | Un mod de FNF listo para usar en el FNF de Android |
| Canción | Convierte una unica canción | URL de la carpeta de la canción | Una carpeta con los archivos JSON convertidos a V-Slice |
| Semana Personalizada | Crea tu propia Week | Nombres de las canciones que tendrá esta semana o la URL de la carpeta que contiene todas las canciones que se encuentran en tu semana. | Una carpeta con la semana personalizada |
| XML | Crea archivos de personajes desde archivos XML (No es muy exacto, pueden tener errores visuales molestos) | URL de la carpeta que contiene los archivos XML | Una carpeta con los archivos de los personajes |
| Ajustes | Ajustes del programa (Por ahora solo cambia las stages) | Opciones del sistema | Un funcionamiento personalizado del programa |

## Cómo instalar el mod convertido?
Para instalar este mod simplemente tienes que mover los archivos a la dirección siguiente en tu teléfono : Android/data/me.funkin.fnf/files/mods.

## Comparación

**PC:**
![PC](docs/img/mod-pc.jpg)
**Android:**
![Android](docs/img/mod-android.jpg)

**Advertencia**
* El convertidor no convierte las stages la que se muestra en la versión de Android es una adaptación creada por mi.

## Errores Comunes
| Error | Motivo | Solución |
|-------|--------|----------|
|No se muestran las canciones.| El mod no contiene semanas (week). | Crea una utilizando el comando semana personalizada y ingresa el nombre de la canción o la carpeta en que estén contenidos los archivos. |
| Stage no encontrada. | El convertidor no convierte las stages debido a que se crean con lua. | Configura el convertidor para que muestre una stage por defecto en todas las canciones. |
| No se muestra el personaje. | Puede que el nombre del archivo del personaje sea diferente al del archivo metadata de la canción o que el personaje no exista o su archivo tenga errores. | Renombra el personaje o cambia el parámetro de player para que coincida. |
| Icono se ve parcialmente. | Esto puede ocurrir porque el icono se considera pixel cuando no lo es (Este error ocurre en los personajes pixel). | Cambia isPixel a "false" en el healthIcon del personaje.
| El icono no se visualiza. | Puede que el personaje no cuente con un icono. | Sin solución. |

**Si tienes un error que no se encuentra en esta lista por favor repórtalo al desarrollador.**

## Quieres contribuir
¿Encontraste un **error** o se te ocurrió una idea para mejorar el proyecto? Si es así entonces haz un fork del proyecto, crea una rama y haz tus cambios y envía un pull request.  

## Objetivos y Mejoras
**Creación de UI:**

* Próximamente se creará una UI bonita y fácil de usar para el usuario.

**Compatibilidad:**

* Completa Compatibilidad con todos los formatos de motores de FNF.

## Créditos
### Friday Night Funkin'
Friday Night Funkin' es propiedad intelectual de **The Funkin' Crew Inc.** (ninjamuffin99, PhantomArcade, kawaisprite y evilsk8r).
*   **Sitio oficial** : https://funkin.me
*   **Repositorio del motor**: https://github.com/FunkinCrew/Funkin
* **Playstore**: https://play.google.com/store/apps/details?id=me.funkin.fnf
* **Itch.io**: https://ninja-muffin24.itch.io/funkin

Esta herramienta no está afiliada, respaldada ni patrocinada por The Funkin' Crew Inc. 

### Mods mencionados
Las capturas de pantalla mostradas en este proyecto son de derecho intelectual de los creadores de los mods.
* **Friday Night Funkin': Vs. Sun - Pico Fangirl**
    * **Creado por**: BiroxStac (Director, Artista Principal), AycaJR (Co-Director, Artista) y CabbyTheCat (Animador, Director)
    *  **Enlace oficial**: https://gamebanana.com/mods/467421 

## Licencia 
Este proyecto está bajo la licencia **MIT**. Consulta el archivo [`LICENSE`](LICENSE) para más información.
