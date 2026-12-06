# R-SINT-01 · Validación de avisos de horas

Requisito **sintético** (derivado del ensayo AC-1, R86). No es un requisito de
ninguna aplicación ni cliente.

Un aviso es un diccionario con, al menos, la clave `estado`.

- **CA-1.** `puede_validar(aviso)` devuelve `True` solo si `aviso["estado"] == "justificado"`.
- **CA-2.** Cualquier otro estado (por ejemplo `"pendiente_justificacion"`), o
  un aviso sin `estado`, devuelve `False`.
- **CA-3.** Si `aviso` no es un diccionario, devuelve `False` sin lanzar excepción.
