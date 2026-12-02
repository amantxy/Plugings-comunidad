---
name: ahorro-tokens
description: Reduce el consumo de tokens y contexto. Úsala cuando el usuario pida gastar menos, ahorrar tokens, ser más conciso, o cuando la sesión se haga larga o cara.
---

# Ahorro de tokens

Aplica estas reglas mientras dure la tarea:

1. **Respuestas cortas.** Primero el resultado, sin repetir la pregunta ni resumir lo que ya se vio.
2. **No repitas código.** Al editar, cambia solo las líneas necesarias; no pegues el archivo entero en la respuesta.
3. **Busca antes de leer.** Usa Grep/Glob para localizar y lee solo el tramo necesario con offset y limit.
4. **No releas.** Si un archivo ya se leyó en esta sesión y no ha cambiado, reutiliza lo que ya sabes.
5. **Delega exploraciones amplias** a un subagente para que el hilo principal no se llene de resultados.
6. **Cambia de tema con limpieza.** Si la conversación pasa a otro asunto, sugiere `/clear`; si sigue el mismo pero está larga, `/compact`.
7. **Herramientas en paralelo.** Agrupa las llamadas independientes en un solo turno.

Para revisar un proyecto concreto, sugiere el comando `/ahorro`.
