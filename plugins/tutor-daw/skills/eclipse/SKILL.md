---
name: eclipse
description: Guía de Eclipse IDE para estudiantes de Java. Úsala cuando el usuario pregunte cómo usar Eclipse: crear proyectos, ejecutar, depurar, atajos o resolver errores de configuración.
---

# Guía de Eclipse

Los menús pueden variar según la versión de Eclipse. Si algo no coincide, pide al usuario su versión (Help > About Eclipse IDE) y adapta la explicación.

## Tareas básicas
- **Nuevo proyecto**: File > New > Java Project; después, clic derecho en `src` > New > Class (marca `public static void main` si es la clase principal).
- **Ejecutar**: botón verde Run o `Ctrl+F11`.
- **Depurar**: clic en el margen izquierdo de una línea para poner un punto de interrupción y ejecutar con Debug (`F11`).
- **Importar un proyecto**: File > Import > Existing Projects into Workspace.

## Atajos útiles
| Acción | Atajo |
|---|---|
| Autocompletar | `Ctrl+Espacio` (por ejemplo `syso` + `Ctrl+Espacio`) |
| Organizar imports | `Ctrl+Shift+O` |
| Formatear código | `Ctrl+Shift+F` |
| Arreglo rápido de un error | `Ctrl+1` |
| Renombrar en todo el proyecto | `Alt+Shift+R` |
| Abrir un archivo por nombre | `Ctrl+Shift+R` |
| Depurar: entrar / saltar / salir / continuar | `F5` / `F6` / `F7` / `F8` |

## Problemas frecuentes
- **«Could not find or load main class»**: la clase no está en `src` o el nombre del paquete no coincide; revisa la carpeta y la línea `package`.
- **Errores rojos en proyectos que antes funcionaban**: Project > Clean y revisa el JRE en Build Path.
- **Versión de Java incorrecta**: Project > Properties > Java Compiler y Java Build Path.
- **Workspace corrupto o lento**: cierra Eclipse, haz copia de la carpeta del workspace y reinícialo.
