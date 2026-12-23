# plugins-comunidad

Marketplace personal de plugins de la comunidad para Claude Code.

## Uso

Añade el marketplace:

```bash
claude plugin marketplace add amantxy/Plugings-comunidad
```

Instala un plugin:

```bash
claude plugin install <plugin>@plugins-comunidad
```

> El nombre del marketplace (`plugins-comunidad`) es el que figura en
> `.claude-plugin/marketplace.json`; el del repositorio en GitHub es
> `amantxy/Plugings-comunidad`.

## Cómo añadir un plugin

1. Revisa antes el plugin: autor, hooks, permisos y si ejecuta código en tu máquina.
2. Añade una entrada al array `plugins` de `.claude-plugin/marketplace.json`
   con el origen en GitHub (`dueño/repo`):

```json
{
  "name": "nombre-del-plugin",
  "description": "Qué hace, en una línea",
  "source": { "source": "github", "repo": "dueño/repo" }
}
```

3. Haz commit y push a la rama principal.
4. Actualiza el marketplace en local: `claude plugin marketplace update plugins-comunidad`.

## Plugins propios

- **ahorro-tokens** (`plugins/ahorro-tokens`): hook que bloquea lecturas enormes de archivos
  (más de 100 KB sin `offset`/`limit`, lockfiles, `node_modules`, minificados), reglas breves de
  respuesta concisa al iniciar la sesión, skill `ahorro-tokens` y comando `/ahorro`.
  Sin red, solo Python 3 estándar. Se desactiva con `AHORRO_TOKENS_OFF=1`.

- **tutor-daw** (`plugins/tutor-daw`): tutor de DAW con skills de HTML/CSS, Java, MySQL, Eclipse y
  VS Code, y comandos `/ejercicio`, `/corrige` y `/simulacro`. Solo markdown: sin hooks ni scripts.

## Recursos para animar con Claude

No son plugins: se clonan o se copian sus prompts. El plugin `lemo-opuscar` sí está en el marketplace.
Fuente de la lista: reel de @dongeeexplica (https://www.instagram.com/reel/Dgdqk6sx_P6/).

| Recurso | Qué es | Licencia |
|---|---|---|
| [mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15) | 15 estilos de motion graphics con película y prompt | MIT |
| [ClaudeAnimationBase](https://github.com/JohnHeibel/ClaudeAnimationBase) | Kit para animar personajes, con guía para el modelo | MIT |
| [opus-video-prompts](https://github.com/joeseesun/opus-video-prompts) | Prompts y casos públicos (en chino) | Sin licencia |
| [awesome-opus5-5-videos](https://github.com/yihui-dev/awesome-opus5-5-videos) | Vídeos virales con su prompt | Ver LICENSE |
| [awesome-claude-5-5-videos](https://github.com/athemeroy/awesome-claude-5-5-videos) | Guía para hacer vídeos con Claude | Ver LICENSE |
| [pdoom-video](https://github.com/mexicat/pdoom-video) | Videoclip en código con letra tipo karaoke | Ver LICENSE |
| [PDoomVideo](https://github.com/JohnHeibel/PDoomVideo) | Otro videoclip de la misma canción | Sin licencia |

## Candidatos pendientes de revisar

- **MemPalace** — https://github.com/MemPalace/mempalace — memoria local de proyectos y conversaciones.
- **OmniRoute** — https://github.com/diegosouzapw/OmniRoute — pasarela local que enruta entre modelos para gastar menos.
