# STT para quechua Collao (`quz`)

Proyecto académico de reconocimiento automático del habla (STT) que compara Whisper y MMS para transcribir quechua Collao.

## Flujo para reproducir

1. Coloca el diccionario y los audios en la carpeta de datos de Google Drive. Consulta [data/README.md](data/README.md) para el formato esperado. Los archivos reales no se incluyen en este repositorio.
2. Abre `notebooks/01_entrenar_comparar.ipynb` en Google Colab, monta Drive, actualiza la ruta del proyecto en la celda de configuración y ejecuta el notebook. Produce métricas y adaptadores para Whisper y MMS.
3. Abre `notebooks/02_preparar_mms.ipynb`, actualiza la ruta y ejecútalo para exportar el adaptador MMS como checkpoint completo y validarlo.
4. Para inferir con MMS, consulta [mms-stt-quz/README.md](mms-stt-quz/README.md).

## Comparación actual

En `test_limpio` (84 audios), MMS ajustado obtiene WER 39,70 % y CER 9,02 %; Whisper LoRA obtiene WER 57,61 % y CER 15,00 %. MMS muestra menor error en esta evaluación. El CSV agregado incluye ambos modelos base y ajustados, por split y por hablante: [comparación completa](results/comparacion_mms_whisper_por_hablante.csv).

Es una ventaja descriptiva sobre este conjunto, no una validación clínica. Los tres hablantes aparecen en train, validation y test, así que no se ha demostrado generalización a voces no vistas. El test limpio tiene 84 ejemplos y está desbalanceado por hablante.

## Datos

El diccionario debe incluir identificador, nombre de audio, transcripción, split y hablante. Se aceptan CSV y Excel. No subas audios ni transcripciones del equipo a GitHub; consulta [data/README.md](data/README.md).

## Modelo MMS

El checkpoint está en el repositorio privado [LosQuechuas/mms-quz-stt](https://huggingface.co/LosQuechuas/mms-quz-stt). Solo las cuentas autorizadas por la organización pueden abrirlo y cargarlo.

## Entorno

Instala las dependencias con `pip install -r requirements.txt`. El entrenamiento MMS se ejecuta en Colab con GPU; la laptop usada en el proyecto no tiene memoria suficiente para entrenarlo localmente.
