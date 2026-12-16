"""Inferencia mínima para el checkpoint completo MMS-quz publicado en HF."""

from __future__ import annotations

import argparse

import librosa
import numpy as np
import soundfile as sf
import torch
from transformers import AutoProcessor, Wav2Vec2ForCTC


IDIOMA = "quz"
FRECUENCIA = 16_000


def cargar_modelo(model_id: str, device: str | None = None):
    device = device or ("cuda" if torch.cuda.is_available() else "cpu")
    processor = AutoProcessor.from_pretrained(model_id, target_lang=IDIOMA)
    if hasattr(processor.tokenizer, "set_target_lang"):
        processor.tokenizer.set_target_lang(IDIOMA)
    # El checkpoint exportado ya contiene los pesos del adaptador MMS. No pasar
    # target_lang aquí: Transformers lo interpreta como una petición de cargar
    # adapter.quz.safetensors/bin por separado.
    model = Wav2Vec2ForCTC.from_pretrained(model_id)
    model.to(device).eval()
    return processor, model, device


@torch.inference_mode()
def transcribir(ruta_audio: str, processor, model, device: str) -> str:
    audio, sr = sf.read(ruta_audio, dtype="float32", always_2d=False)
    if audio.ndim == 2:
        audio = audio.mean(axis=1)
    if sr != FRECUENCIA:
        audio = librosa.resample(audio, orig_sr=sr, target_sr=FRECUENCIA)
    audio = np.asarray(audio, dtype=np.float32)
    entradas = processor(audio, sampling_rate=FRECUENCIA, return_tensors="pt")
    entradas = {k: v.to(device) for k, v in entradas.items()}
    logits = model(**entradas).logits
    return processor.batch_decode(torch.argmax(logits, dim=-1))[0].strip()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audio", help="Ruta a un WAV u otro audio legible por soundfile")
    parser.add_argument(
        "--model",
        default="ORGANIZACION/mms-quz-stt",
        help="ID del repositorio Hugging Face o ruta al checkpoint exportado",
    )
    parser.add_argument("--device", default=None, help="cuda o cpu; por defecto autodetecta")
    args = parser.parse_args()
    processor, model, device = cargar_modelo(args.model, args.device)
    print(transcribir(args.audio, processor, model, device))


if __name__ == "__main__":
    main()
