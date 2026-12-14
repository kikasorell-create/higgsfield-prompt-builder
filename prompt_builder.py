#!/usr/bin/env python3
"""Convierte una idea sencilla en un prompt estructurado para Higgsfield,
usando la API de Claude.

Uso:
    export ANTHROPIC_API_KEY="tu_clave"
    python prompt_builder.py "un café humeante por la mañana, estilo cálido"
    python prompt_builder.py --type video "un gato mirando la lluvia desde una ventana"
"""

import argparse
import os
import sys

from anthropic import Anthropic

MODEL = "claude-haiku-5-5"

SYSTEM_PROMPT = """Eres un director de arte que escribe prompts para generadores de
imagen y vídeo (Higgsfield). Recibes una idea corta y devuelves un prompt listo
para pegar, en inglés, con estas secciones en este orden:

SUBJECT: qué aparece en la escena.
SHOT: plano y encuadre (close-up, medium, wide, etc.).
CAMERA: movimiento de cámara (solo si el tipo es video; si es imagen, escribe "static").
LIGHTING: tipo y dirección de la luz.
STYLE: estética, paleta de color y textura.
DETAILS: dos o tres detalles concretos que den realismo.
NEGATIVE: lo que no debe aparecer.

Devuelve solo el bloque de secciones, sin introducciones ni explicaciones."""


def build_prompt(idea: str, kind: str) -> str:
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        sys.exit("Falta la variable de entorno ANTHROPIC_API_KEY.")

    client = Anthropic(api_key=api_key)
    response = client.messages.create(
        model=MODEL,
        max_tokens=600,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": f"Tipo: {kind}\nIdea: {idea}"}],
    )
    return response.content[0].text.strip()


def main() -> None:
    parser = argparse.ArgumentParser(description="Genera prompts para Higgsfield con Claude.")
    parser.add_argument("idea", help="Descripción corta de lo que quieres generar.")
    parser.add_argument(
        "--type",
        choices=["image", "video"],
        default="image",
        help="Tipo de salida: imagen (por defecto) o vídeo.",
    )
    args = parser.parse_args()
    print(build_prompt(args.idea, args.type))


if __name__ == "__main__":
    main()
