# Notebooks

## `01_entrenar_comparar.ipynb`

Lee el diccionario y los audios desde `data/`, entrena/evalúa Whisper y MMS, y guarda métricas en `results/` y adaptadores en `mms-stt-quz/adaptadores/`.

## `02_preparar_mms.ipynb`

Toma el adaptador MMS más reciente, ejecuta `mms-stt-quz/exportar_checkpoint.py`, valida que el checkpoint completo reproduzca el adaptador y guarda la evaluación en `results/validacion_mms/`. El checkpoint queda en `mms-stt-quz/checkpoint_completo/`.


