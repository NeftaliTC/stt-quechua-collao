# Resultados de la comparación STT

`comparacion_mms_whisper_por_hablante.csv` reúne las métricas de MMS y Whisper, sus versiones base y ajustadas, y el desglose por hablante. Los modelos se evaluaron sobre los mismos 85 audios de test y los mismos 84 audios de `test_limpio`. WER y CER son porcentajes; menos es mejor.

## Test limpio: resultados globales

| Modelo | Versión | n | WER (IC 95 %) | CER (IC 95 %) |
| --- | --- | ---: | ---: | ---: |
| MMS-1B-all | Base sin adaptar | 84 | 47,76 (41,35–52,98) | 10,90 (8,75–13,41) |
| MMS-1B-all | Adaptador quz + Collao | 84 | 39,70 (33,43–45,04) | 9,02 (6,81–11,51) |
| Whisper-small | Base sin ajustar | 84 | 128,66 (118,48–139,51) | 38,17 (34,40–42,39) |
| Whisper-small | LoRA + Collao | 84 | 57,61 (51,32–63,31) | 15,00 (12,19–17,72) |

Los puntos estimados favorecen a MMS ajustado frente a Whisper LoRA por 17,91 puntos de WER y 5,98 puntos de CER. Es una comparación descriptiva; no se hizo una prueba estadística pareada de la diferencia entre modelos.

## Test limpio: por hablante

| Hablante | n | MMS base WER / CER | MMS ajustado WER / CER | Whisper base WER / CER | Whisper LoRA WER / CER |
| --- | ---: | ---: | ---: | ---: | ---: |
| B01 | 9 | 66,67 / 18,18 | 39,39 / 10,28 | 136,36 / 62,45 | 78,79 / 27,27 |
| B02 | 13 | 25,93 / 5,27 | 16,67 / 2,64 | 107,41 / 29,89 | 44,44 / 8,35 |
| B03 | 62 | 50,00 / 11,23 | 44,76 / 10,19 | 132,26 / 37,11 | 57,66 / 14,97 |

El CSV también contiene los resultados del test completo (85 audios) y validation, junto con los intervalos globales disponibles.

## Alcance y límites

Los tres hablantes aparecen en train, validation y test. Estos resultados no miden generalización a hablantes nuevos. Además, los grupos por hablante son pequeños y desiguales, por lo que sus métricas son más variables.

`test_limpio` contiene 84 de los 85 audios de test tras excluir una frase normalizada que aparece en train o validation. No se incluyen audios, transcripciones ni predicciones individuales.

El resultado actual favorece a MMS como candidato para continuar el prototipo académico. No es validación clínica y no debe usarse para tomar decisiones médicas. El modelo y el corpus necesitan evaluación por hablantes nativos y con más voces.
