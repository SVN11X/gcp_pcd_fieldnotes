[Read this page in English](README.en.md)

# gcp_pcd_fieldnotes

Presentaciones en español para estudiar desde cero el examen de Google Cloud para desarrolladores.

![Una pregunta en inglés, un clic marca la respuesta correcta y otro muestra la explicación.](docs/images/quiz.es.svg)

## La idea en un minuto

Quieres rendir el examen Professional Cloud Developer y partes de cero. La documentación es enorme y está en inglés.

Este repositorio, una carpeta con historial de cambios, lo convierte en presentaciones que explican una idea por clic:

1. **📥 Baja** las presentaciones.
2. **📖 Estudia** un módulo en modo presentación.
3. **❓ Responde** la pregunta en inglés, como en el examen.
4. **✅ Comprueba** la respuesta y lee la explicación en español.

También sirve a quien enseña. Es material independiente, sin relación ni aval de Google. Está en borrador.

## Palabras que vas a encontrar

| Palabra | Qué significa |
| --- | --- |
| Nube | Computadores de otra empresa que usas por internet. |
| Desarrollador | Quien escribe programas. |
| Módulo | Una parte del curso sobre un tema. |
| Git LFS | Un complemento de Git para descargar archivos grandes. |
| Terminal | La ventana donde se dan órdenes con texto. |

## Inicio rápido

Necesitas [Git](https://git-scm.com/downloads), [Git LFS](https://git-lfs.com/) y PowerPoint. Escribe en una terminal:

```bash
git lfs install
git clone https://github.com/SVN11X/gcp_pcd_fieldnotes
```

Abre los archivos de `decks/` con PowerPoint en modo presentación, para que funcionen los clics. El módulo 01 viene en un archivo por capítulo.

## Un paso más: qué pasa por dentro

![El contenido y las preguntas entran en un programa que arma las presentaciones.](docs/images/build.es.svg)

El contenido y las preguntas entran en un programa que arma las presentaciones. Para volver a crearlas necesitas [Python](https://www.python.org/downloads/) 3.11 y una copia de [gcp-pptx-template](https://github.com/SVN11X/gcp-pptx-template), la plantilla de diseño, junto a esta carpeta, en la versión que indica `templates/gcp-pptx-template.json`:

```bash
pip install python-pptx lxml pillow fonttools
python scripts/build_decks.py
```

Algunos capítulos se editan a mano en PowerPoint y el programa no los sobrescribe.

## Para profundizar

| Si quieres | Lee |
| --- | --- |
| Ver cada presentación y el detalle anterior | [Referencia](docs/reference.md) |
| Entender cómo se arman | [Cómo funciona](docs/how-it-works.md) |
| Conocer el formato del contenido | [Formato de las presentaciones](docs/specs/deck-sources.md) |

## Contribuir

Propón una tarea con el formulario de GitHub. Los cambios siguen `AGENTS.md` y `.github/pull_request_template.md`.

## Licencia

El texto original y los programas usan la licencia [CC BY 4.0](LICENSE). No cubre el banco de preguntas de `content/question-bank/`, que viene de un sitio de práctica de terceros, ni los nombres, logos y documentación de Google Cloud, ni las fotos e iconos de la plantilla.

<details>
<summary>Estándar del repositorio (SVN11X/standards@v1.32.1, perfil: docs)</summary>

`AGENTS.md` lo escribe un programa, así que no lo edites a mano. Para volver a crearlo o hacer la revisión en tu equipo:

```bash
pip install pyyaml
git clone --depth 1 --branch v1.32.1 https://github.com/SVN11X/standards .standards
python .standards/scripts/standard.py agents .
python .standards/scripts/standard.py check .
```

</details>
