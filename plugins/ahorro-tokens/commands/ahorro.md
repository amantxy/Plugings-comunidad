---
description: Audita el proyecto actual y propone cómo gastar menos tokens
allowed-tools: Read, Glob, Grep, Bash(wc:*), Bash(du:*)
---

Revisa el proyecto actual en busca de causas de gasto innecesario de contexto y propón como máximo cinco acciones concretas, ordenadas por impacto.

Comprueba:
1. Tamaño de `CLAUDE.md` y de los archivos que importa (si pasa de unas 200 líneas, propón recortarlo).
2. Archivos muy grandes que no deberían leerse enteros (lockfiles, minificados, datos, volcados).
3. Carpetas generadas o de dependencias que convendría excluir de las búsquedas.
4. Instrucciones repetidas o contradictorias entre archivos de configuración.

No modifiques nada. Termina con la lista de acciones, cada una en una línea, indicando el archivo afectado.
