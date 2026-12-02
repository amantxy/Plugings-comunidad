---
name: vscode
description: Guía de Visual Studio Code para estudiantes de DAW. Úsala cuando el usuario pregunte cómo usar VS Code: instalar extensiones, ejecutar HTML o Java, depurar, usar la terminal o atajos.
---

# Guía de Visual Studio Code

Los menús y nombres de extensiones pueden variar con las versiones. Si algo no coincide, pide una captura o la versión (Help > About).

## Configuración inicial recomendada
- **HTML/CSS**: extensión *Live Server* para ver los cambios al guardar; Emmet viene incluido (escribe `!` y pulsa `Tab` para una plantilla HTML).
- **Java**: *Extension Pack for Java* (necesita un JDK instalado). Después, abre la carpeta del proyecto y usa el botón Run sobre el `main`.
- **SQL**: una extensión de MySQL es opcional; muchas veces es más claro usar el cliente de MySQL o Workbench.

## Atajos útiles
| Acción | Atajo |
|---|---|
| Paleta de comandos | `Ctrl+Shift+P` |
| Abrir archivo por nombre | `Ctrl+P` |
| Terminal integrada | ``Ctrl+` `` |
| Formatear documento | `Alt+Shift+F` |
| Renombrar símbolo | `F2` |
| Arreglo rápido | `Ctrl+.` |
| Comentar línea | `Ctrl+/` |
| Depurar: iniciar / punto de interrupción | `F5` / `F9` |
| Depurar: saltar / entrar / salir | `F10` / `F11` / `Shift+F11` |

## Problemas frecuentes
- **«Java runtime could not be located»**: instala un JDK y revisa la variable `JAVA_HOME`.
- **Live Server no refresca**: abre la **carpeta** del proyecto (File > Open Folder), no un archivo suelto.
- **Formato que no se aplica al guardar**: activa *Format On Save* en la configuración y comprueba que hay un formateador para ese lenguaje.
- **Terminal que no reconoce `java` o `node`**: cierra y vuelve a abrir VS Code tras instalar o cambiar el PATH.
