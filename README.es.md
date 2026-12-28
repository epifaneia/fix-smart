# Huecos de la ayuda

¿Qué preguntan los visitantes de una web con AI Connect que la [página de ayuda](https://tensorpass.app/help) todavía no contesta?

**[Todo el camino, en una página](https://epifaneia.dev/help-gaps/?lang=es)**, con la razón de cada paso y sin palabras técnicas. En este repositorio están los datos y el código.

Este pequeño estudio lee los mensajes públicos de [tensorpass/aiconnect](https://github.com/tensorpass/aiconnect/issues) y termina en respuestas listas para pegar en esa página. Primero, el resultado:

<!-- BEGIN result -->
|  | Respuesta (en inglés) | Nota | Dolor | Personas que lo preguntan | ¿Está hoy en la ayuda? |
| --- | --- | --- | --- | --- | --- |
| 1 | [I removed an account. Can a site still use my AI?](4-answers/remove-account.md) | 6.6 | 8 | 14 | En parte |
| 2 | [Can I ask without an AI account? How many free answers do I get?](4-answers/free-answers.md) | 6.3 | 4 | 26 | No |
| 3 | [I signed in on the site, without AI Wallet. Who can read my sign in?](4-answers/direct-sign-in.md) | 6.1 | 8 | 3 | No |
| 4 | [I forgot my password, or I lost my recovery words](4-answers/forgot-password.md) | 5.7 | 10 | 4 | En parte |
| 5 | [Does a free account work, or do I need a paid plan?](4-answers/which-plan.md) | 5.5 | 6 | 13 | En parte |
<!-- END result -->

[Guide in English](README.md) · [Todas las decisiones, en inglés](DECISIONS.md)

## La guía: cuatro pasos, y la razón de cada uno

| Paso | Qué hay ahí | Por qué hace falta |
| --- | --- | --- |
| [1. Investigación](1-research/README.md) | Las preguntas que hace la gente y lo que dice hoy la ayuda sobre cada una. | Antes de escribir una respuesta hay que saber que el hueco es real. |
| [2. Buscador](2-search/README.md) | Una herramienta pequeña que encuentra los mensajes con la misma duda, por su significado. | La gente pregunta lo mismo con palabras distintas, y al contar palabras se escapan algunos. |
| [3. Prioridad](3-priority/README.md) | Una nota por pregunta: cuánto duele no saber la respuesta y cuántas veces pasa, también a quien nunca escribe. | La pregunta más repetida no siempre es la que más le cuesta a la gente. |
| [4. Respuestas](4-answers/README.md) | Una respuesta por cada pregunta elegida, con sus fuentes, lo que falta confirmar y quién la pidió primero. | Solo ahora se sabe qué merece la pena escribir. |

![Cada pregunta según sus quejas y su dolor](3-priority/priority.svg)

## Cómo se mantiene al día

Cada dato está en un solo sitio, y un comando reescribe a partir de él las tablas, los números y el gráfico:

```
python update.py            reconstruye todo con los datos de este repositorio
python update.py --fetch    antes trae los mensajes nuevos y la página de ayuda actual
```

- En cada cambio, [una comprobación](.github/workflows/check.yml) lo reconstruye todo y falla si alguna página ya no coincide con sus datos.
- Una vez al día, [otra](.github/workflows/refresh.yml) trae los mensajes nuevos. Propone una pregunta para cada uno y los deja para que los revise una persona.
- Si la página de ayuda empieza a contestar una pregunta, o quita una frase citada aquí, sale en esta lista:

<!-- BEGIN state -->
Datos hasta el mensaje [#1885](https://github.com/tensorpass/aiconnect/issues/1885), del 2026-12-28. Claude Opus 5.6 clasificó los mensajes, y cada uno está enlazado para que cualquiera lo compruebe. Daniel Martín diseñó la nota y aprobó las respuestas el 2026-12-28.

- Mensajes nuevos por revisar: 4.
- Cambios de la página de ayuda por comprobar: 0.
- Preguntas elegidas que aún no tienen respuesta: 0.
<!-- END state -->

## Lo que no puede decir

- **Quien escribe en GitHub no es quien visita una web.** Muchos de estos mensajes son de gente que prueba el producto, a veces para pedir trabajo. Enseñan qué confunde a quien llega nuevo, y no cuántos visitantes se atascan. El suelo del paso 3 corrige una parte.
- **El dolor es un juicio.** Cada punto tiene su razón en [un archivo](3-priority/ratings.json), y se puede discutir y cambiar.
- **Las respuestas salen de la documentación pública de TensorPass.** Los pasos no se han probado uno a uno en la cartera. Lo que la documentación deja abierto está en cada respuesta, en «To confirm before publishing».

## Cómo está hecho

Daniel Martín ([epifaneia](https://epifaneia.dev)) diseñó los cuatro pasos, la nota y la actualización automática. Ayudaron dos modelos:

- Claude Opus 5.6, en Claude Code: escribió el código, clasificó los mensajes, puntuó las preguntas y redactó las respuestas.
- mxbai-embed-large, en un ordenador local: compara el significado de los mensajes.

Este repositorio guarda el número, el título, la fecha y el enlace de cada mensaje. No guarda nombres ni el texto de los mensajes. El código tiene [licencia Apache 2.0](LICENSE).
