# Higgsfield Prompt Builder

Convierte una idea corta en un prompt estructurado para generar imágenes o vídeos en Higgsfield. Usa la API de Claude para escribir el prompt con plano, cámara, luz, estilo y negativos.

## Instalación

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY="tu_clave"
```

La clave se lee del entorno. No se guarda en ningún archivo.

## Uso

Imagen (por defecto):

```bash
python prompt_builder.py "un café humeante por la mañana, estilo cálido"
```

Vídeo:

```bash
python prompt_builder.py --type video "un gato mirando la lluvia desde una ventana"
```

## Ejemplo de salida

Entrada: `un café humeante por la mañana, estilo cálido` (imagen)

```
SUBJECT: a ceramic cup of black coffee with steam rising, on a wooden table
SHOT: close-up, slightly high angle
CAMERA: static
LIGHTING: soft morning sunlight from a window on the left
STYLE: warm amber palette, natural grain, shallow depth of field
DETAILS: a few crumbs on the table, a folded linen napkin, dust particles in the light
NEGATIVE: text, logos, people, plastic, oversaturated colors
```

## Licencia

MIT. Ver [LICENSE](LICENSE).
