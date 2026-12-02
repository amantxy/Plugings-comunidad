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

- **tutor-daw** (`plugins/tutor-daw`): tutor de DAW 1 con skills de HTML/CSS, Java, MySQL, Eclipse y
  VS Code, y comandos `/ejercicio`, `/corrige` y `/simulacro`. Solo markdown: sin hooks ni scripts.

## Candidatos pendientes de revisar

- **MemPalace** — https://github.com/MemPalace/mempalace — memoria local de proyectos y conversaciones.
- **OmniRoute** — https://github.com/diegosouzapw/OmniRoute — pasarela local que enruta entre modelos para gastar menos.
