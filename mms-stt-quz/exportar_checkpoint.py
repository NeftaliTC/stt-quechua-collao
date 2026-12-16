"""Exporta MMS-1B-all + adaptador quz como checkpoint completo de Transformers.

Ejecutar preferentemente en Colab con RAM suficiente. Este script no sube nada
a Hugging Face: solo crea una carpeta local lista para revisar y publicar.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import torch
from safetensors.torch import load_file
from transformers import AutoProcessor, Wav2Vec2ForCTC


BASE_DEFAULT = "facebook/mms-1b-all"
ADAPTER_DEFAULT = "models/20261122_entrenar_mms/adapter.quz.safetensors"
OUTPUT_DEFAULT = "entrega_huggingface_mms/mms-quz-completo"
LANG_DEFAULT = "quz"


def exportar(base: str, adaptador: Path, salida: Path, idioma: str, dtype: str) -> None:
    if not adaptador.is_file():
        raise FileNotFoundError(f"No encuentro el adaptador: {adaptador.resolve()}")

    torch_dtype = torch.float16 if dtype == "float16" else torch.float32
    print(f"Cargando procesador {base} para {idioma}…")
    processor = AutoProcessor.from_pretrained(base, target_lang=idioma)
    if hasattr(processor.tokenizer, "set_target_lang"):
        processor.tokenizer.set_target_lang(idioma)

    print(f"Cargando checkpoint base {base} ({dtype})…")
    model = Wav2Vec2ForCTC.from_pretrained(
        base,
        target_lang=idioma,
        layerdrop=0.0,
        ctc_loss_reduction="mean",
        pad_token_id=processor.tokenizer.pad_token_id,
        vocab_size=len(processor.tokenizer),
        ignore_mismatched_sizes=True,
        torch_dtype=torch_dtype,
        low_cpu_mem_usage=True,
    )

    print(f"Cargando pesos ajustados: {adaptador}…")
    state = load_file(str(adaptador), device="cpu")
    incompatible = model.load_state_dict(state, strict=False)
    if incompatible.unexpected_keys:
        raise ValueError(
            "El adaptador contiene claves que MMS no reconoce: "
            + ", ".join(incompatible.unexpected_keys[:10])
        )
    print(
        f"Pesos del adaptador aplicados. Parámetros no incluidos en el adaptador "
        f"(se conservan del base): {len(incompatible.missing_keys)}."
    )

    salida.mkdir(parents=True, exist_ok=True)
    print(f"Guardando checkpoint completo en {salida.resolve()}…")
    model.save_pretrained(
        salida,
        safe_serialization=True,
        max_shard_size="2GB",
    )
    processor.save_pretrained(salida)
    print("Exportación terminada. Revisa los archivos antes de subirlos.")
    print(f"Carpeta: {salida.resolve()}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", default=BASE_DEFAULT)
    parser.add_argument("--adapter", type=Path, default=Path(ADAPTER_DEFAULT))
    parser.add_argument("--output", type=Path, default=Path(OUTPUT_DEFAULT))
    parser.add_argument("--language", default=LANG_DEFAULT)
    parser.add_argument("--dtype", choices=("float32", "float16"), default="float32")
    args = parser.parse_args()
    exportar(args.base, args.adapter, args.output, args.language, args.dtype)


if __name__ == "__main__":
    main()
