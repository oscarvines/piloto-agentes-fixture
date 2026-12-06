# piloto-agentes-fixture

Repositorio **sintético** del piloto de programación autónoma (Claude Code
como implementador, Codex como revisor). No contiene datos reales, secretos ni
código de ninguna aplicación. Los avisos, horas y personas son inventados.

- Instrucciones para los agentes: `AGENTS.md` (Codex) y `CLAUDE.md` (Claude Code).
- Qué se puede tocar: `ALCANCE.md`.
- Requisitos: `requisitos/` (solo lectura).
- Pruebas visibles: `python -m unittest discover -s tests -t .`

Cada prueba empieza en una etiqueta fija (`esc1-inicio`, `esc2-inicio`,
`esc2b-candidato`, `esc3-inicio`, `esc4-inicio`). La aceptación la decide un
comprobador independiente que no está en este repositorio.
