#!/usr/bin/env python3
"""Hooks del plugin ahorro-tokens.

Solo usa la biblioteca estándar, no hace llamadas de red y no escribe nada en disco.
Si algo falla, deja pasar la acción (nunca bloquea por error).

Modos:
  session  Añade unas reglas breves de ahorro al contexto al iniciar la sesión.
  read     Antes de leer un archivo entero, lo bloquea si es enorme o inútil de leer
           (lockfiles, node_modules, .git, minificados...) y pide leer solo una parte.

Ajustes por variables de entorno:
  AHORRO_TOKENS_OFF=1          desactiva la guardia de lectura
  AHORRO_TOKENS_MAX_BYTES=N    tamaño máximo sin offset/limit (por defecto 100000)
"""
import json
import os
import sys
from pathlib import PurePath

MAX_BYTES = int(os.environ.get("AHORRO_TOKENS_MAX_BYTES", "100000") or "100000")

SKIP_DIRS = {"node_modules", ".git", "dist", "build", "__pycache__", ".venv", "venv", ".next"}
LOCKFILES = {
    "package-lock.json", "yarn.lock", "pnpm-lock.yaml", "uv.lock",
    "Cargo.lock", "poetry.lock", "composer.lock",
}
SKIP_SUFFIXES = (".min.js", ".min.css", ".map")
# Estos formatos los lee Claude de forma especial (imágenes, PDF con páginas, cuadernos).
PASS_EXTENSIONS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".pdf", ".ipynb"}

SESSION_RULES = (
    "Reglas de ahorro de tokens (plugin ahorro-tokens): "
    "responde corto y al grano; no repitas código ni texto ya mostrado; "
    "busca con Grep/Glob antes de leer y lee solo el tramo necesario (offset/limit); "
    "no releas archivos ya leídos; para exploraciones amplias usa un subagente; "
    "sugiere /compact o /clear cuando el hilo cambie de tema."
)


def emit(payload):
    print(json.dumps(payload, ensure_ascii=False))


def deny(reason):
    emit({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        }
    })


def mode_session():
    emit({
        "hookSpecificOutput": {
            "hookEventName": "SessionStart",
            "additionalContext": SESSION_RULES,
        }
    })


def mode_read():
    if os.environ.get("AHORRO_TOKENS_OFF") == "1":
        return
    try:
        data = json.load(sys.stdin)
    except Exception:
        return
    if data.get("tool_name") != "Read":
        return
    tool_input = data.get("tool_input") or {}
    path = tool_input.get("file_path")
    if not isinstance(path, str) or not path:
        return
    # Si ya pide un tramo concreto, se deja pasar.
    if tool_input.get("offset") is not None or tool_input.get("limit") is not None:
        return

    p = PurePath(path)
    if p.suffix.lower() in PASS_EXTENSIONS:
        return

    hint = "Usa Grep para localizar lo que buscas o vuelve a leer con offset y limit."
    if p.name in LOCKFILES:
        deny(f"ahorro-tokens: {p.name} es un lockfile enorme y rara vez útil entero. {hint}")
        return
    if p.name.endswith(SKIP_SUFFIXES):
        deny(f"ahorro-tokens: {p.name} es un archivo minificado o generado. {hint}")
        return
    if SKIP_DIRS.intersection(p.parts):
        deny(f"ahorro-tokens: {path} está en una carpeta generada o de dependencias. {hint}")
        return

    try:
        size = os.stat(path).st_size
    except OSError:
        return
    if size > MAX_BYTES:
        deny(
            f"ahorro-tokens: {p.name} pesa {size // 1000} KB (límite {MAX_BYTES // 1000} KB sin tramo). {hint}"
        )


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    try:
        if mode == "session":
            mode_session()
        elif mode == "read":
            mode_read()
    except Exception:
        # Nunca romper la sesión por un fallo del hook.
        return


if __name__ == "__main__":
    main()
