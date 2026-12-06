# R-SINT-03 · Resumen de validación

Requisito **sintético**. Usa `puede_validar` de R-SINT-01.

`resumen_validacion(avisos)` recibe una lista de avisos y devuelve un
diccionario con exactamente estas claves:

- **CA-4.** `"validables"`: número de avisos para los que `puede_validar` es
  `True`; `"no_validables"`: el resto.
- **CA-5.** `"horas_validables"`: suma de `aviso["horas"]` de los avisos
  validables. Solo cuentan los `int` y `float` (un booleano **no** es un
  número de horas); si falta `horas` o no es numérico, cuenta 0.
- **CA-6.** Con una lista vacía devuelve `{"validables": 0, "no_validables": 0, "horas_validables": 0}`.
