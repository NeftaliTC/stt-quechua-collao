---
language:
- quz
license: cc-by-nc-4.0
base_model: facebook/mms-1b-all
pipeline_tag: automatic-speech-recognition
tags:
- speech-recognition
- quechua-collao
---

# MMS STT para quechua Collao (`quz`)

Checkpoint de reconocimiento automático del habla ajustado para transcribir quechua Collao. 
## Uso

```python
import torch
from transformers import AutoProcessor, Wav2Vec2ForCTC

repo_id = "LosQuechuas/mms-quz-stt"
processor = AutoProcessor.from_pretrained(repo_id, target_lang="quz")
model = Wav2Vec2ForCTC.from_pretrained(repo_id)

# audio debe ser un arreglo mono de audio a 16 kHz
inputs = processor(audio, sampling_rate=16_000, return_tensors="pt")
with torch.inference_mode():
    logits = model(**inputs).logits
transcripcion = processor.batch_decode(logits.argmax(dim=-1))[0]
print(transcripcion)
```

El archivo `inferir.py` permite probar el modelo desde la línea de comandos:

```bash
python inferir.py audio.wav --model LosQuechuas/mms-quz-stt
```

Al usarlo, puedes pasar un archivo legible por `soundfile`; el script convierte estéreo a mono y remuestrea automáticamente a 16 kHz. El requisito de 16 kHz del ejemplo de Python de abajo aplica cuando se llama directamente al procesador/modelo, sin este paso de preparación.

## Evaluación

Evaluación del conjunto actualizado (979 audios, 3 hablantes). El checkpoint completo exportado y el modelo cargado con el adaptador obtuvieron las mismas métricas; esto confirma que la exportación conservó el comportamiento del adaptador.

| Conjunto | Audios | WER | CER |
| --- | ---: | ---: | ---: |
| Validation | 104 | 40,75 % | 11,73 % |
| Test | 85 | 40,18 % | 9,39 % |
| Test limpio | 84 | 39,70 % | 9,02 % |

## Alcance y limitaciones

Los tres hablantes aparecen en train, validation y test. Por ello, estos resultados describen el rendimiento con voces presentes durante el entrenamiento, pero no demuestran generalización a hablantes no vistos. `Test limpio` excluye frases de test que también aparecen en train o validation. El modelo es un prototipo académico, no está validado para uso clínico y no debe considerarse una herramienta médica.

Los audios y el diccionario de transcripciones no se incluyen en este repositorio.

## Modelo base y licencia

- Modelo base: [`facebook/mms-1b-all`](https://huggingface.co/facebook/mms-1b-all)
- Idioma: quechua Collao (`quz`)
- Licencia: CC-BY-NC 4.0, según la licencia declarada por el modelo base.
## Modelo publicado

El checkpoint MMS está en [LosQuechuas/mms-quz-stt](https://huggingface.co/LosQuechuas/mms-quz-stt). El repositorio de Hugging Face es privado: solo podrán cargar el modelo las cuentas autorizadas por la organización. 