# ¿Qué debería explicar ahora la ayuda?

Las dudas de la gente cambian, y [TensorPass](https://tensorpass.app) también. Esta es una manera de seguir encontrando qué arreglos merecen atención primero: una respuesta que falta en su [página de ayuda](https://tensorpass.app/help) o un fallo que reportar.

**[Verlo en una página](https://epifaneia.dev/help-gaps/?lang=es)**, y acercarse hasta donde apetezca.

[Guide in English](README.md) · [Todas las decisiones, en inglés](DECISIONS.md)

## La rueda

| Paso | En una frase | Dónde |
| --- | --- | --- |
| 1. Escuchar | Lo que la gente escribe, lo que probamos nosotros y lo que se arregló en un solo idioma. | [Investigación](1-research/README.md) · [Fallos](1-research/bugs/README.md) |
| 2. Agrupar | Juntamos las dudas que son la misma, aunque las palabras sean distintas. | [Buscador](2-search/README.md) |
| 3. Elegir | Pasa mucho y además duele: las dos cosas a la vez. | [Prioridad](3-priority/README.md) |
| 4. Quién falta | Hay gente que nunca escribe. También cuenta. | [Prioridad](3-priority/README.md#people-who-never-write-count-too) |
| 5. Responder | Corto, con palabras sencillas y revisado por una persona. Si en realidad es un fallo, hacemos un reporte de bug. | [Respuestas](4-answers/README.md) |
| 6. Volver a empezar | Algo cambia, y damos otra vuelta. | [Más abajo](#cómo-sigue-girando) |

Cada página empieza con palabras sencillas. Los números, la fórmula y el gráfico están plegados al final, para quien los quiera.

## Cómo sigue girando

Un programa busca mensajes nuevos y cambios en la página de ayuda. Sugiere dónde va cada mensaje, vuelve a contar y rehace todas las páginas. También vuelve a pasar por el filtro del chat las preguntas que antes rechazaba. Una persona, con ayuda de la IA, decide cuánto duele una duda nueva, escribe y aprueba cada respuesta, y prueba y reporta cada fallo.

<details><summary><b>Por dentro</b></summary>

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

</details>

## Lo que encontró la primera vez

<!-- BEGIN result -->
| Respuesta (en inglés) | Por qué está aquí |
| --- | --- |
| [I removed an account. Can a site still use my AI?](4-answers/remove-account.md) | La web puede seguir usando otra de tus cuentas. |
| [Can I ask without an AI account? How many free answers do I get?](4-answers/free-answers.md) | Es lo que más pregunta la gente. |
| [I signed in on the site, without AI Wallet. Who can read my sign in?](4-answers/direct-sign-in.md) | La web que visitas puede leer tu acceso. |
| [I forgot my password, or I lost my recovery words](4-answers/forgot-password.md) | Puedes perder tu cartera para siempre. |
| [Does a free account work, or do I need a paid plan?](4-answers/which-plan.md) | Puede que pagues un plan que no necesitas. |
<!-- END result -->

## Lo que no puede decir

- **Quien escribe en GitHub no es quien visita una web.** Muchos de estos mensajes son de gente que prueba el producto, a veces para pedir trabajo. Enseñan qué confunde a quien llega nuevo, y no cuántos visitantes se atascan. El paso 3 corrige una parte.
- **El dolor es un juicio.** Cada punto tiene su razón en [un archivo](3-priority/ratings.json), y se puede discutir y cambiar.
- **Las respuestas salen de la documentación pública de TensorPass.** Los pasos no se han probado uno a uno en la cartera. Lo que la documentación deja abierto está en cada respuesta, en «To confirm before publishing».

## Cómo está hecho

Daniel Martín ([epifaneia](https://epifaneia.dev)) diseñó los cuatro pasos, la nota y la actualización automática. Ayudaron dos modelos:

- Claude Opus 5.6, en Claude Code: escribió el código, clasificó los mensajes, puntuó las preguntas y redactó las respuestas.
- mxbai-embed-large, en un ordenador local: compara el significado de los mensajes.

Este repositorio guarda el número, el título, la fecha y el enlace de cada mensaje. No guarda nombres ni el texto de los mensajes. El código tiene [licencia Apache 2.0](LICENSE).
