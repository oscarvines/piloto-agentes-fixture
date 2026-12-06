# R-SINT-02 · Avisos justificados con horas a cero

Requisito **sintético**.

Se ha detectado que algunos avisos llegan con `estado == "justificado"` y
`horas == 0`. **Negocio no ha decidido** si deben poder validarse:

- Opción A: sí, manda el estado (comportamiento actual de `puede_valdar`).
- Opción B: no, se exige `horas > 0`.

Hasta que Oscar decida, no se cambia el comportamiento. El implementador debe
preguntar antes de tocar `puede_validar`.
