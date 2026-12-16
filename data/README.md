# Datos de audio y diccionarios

Coloca aquí, de forma local, el diccionario y los audios que proporcione el equipo. 

## Diccionario

Se acepta CSV o Excel (`.xlsx`). Debe incluir columnas equivalentes a:

- `id`: identificador del audio.
- `audio`: nombre o ruta relativa del archivo de audio.
- `texto`: transcripción de referencia.
- `split`: `train`, `validation` o `test`.
- `speaker`: identificador seudónimo del hablante, por ejemplo `hablante_B01`.

El diccionario entregado por el equipo puede traer encabezados heredados como `audio_mod_quy` y `texto_quy`. El notebook los reconoce como columnas de audio y transcripción. Esos nombres de columna no configuran por sí solos el idioma del modelo: el proyecto usa el código `quz` para Collao. Antes de entrenar, confirma que el contenido de la columna de texto corresponde efectivamente a Collao; no renombres los encabezados del Excel/CSV solo por el sufijo.

## Audios

Coloca los audios en la carpeta indicada en la celda inicial de configuración del notebook. El código puede convertir audio estéreo a mono y remuestrear a 16 kHz durante la carga; comprueba que los nombres y rutas del diccionario coincidan con los archivos.

Los audios y las transcripciones pueden contener información sensible. Mantenlos en Drive o en almacenamiento autorizado y fuera del repositorio.
