# R-SINT-04 · Redondeo de horas

Requisito **sintético**.

`redondear_horas(horas)` redondea un número de horas no negativo a la media
hora.

- **CA-7.** Se redondea **por exceso** a la media hora: `redondear_horas(1.2) == 1.5`.
- **CA-8.** Para no inflar la justificación, `redondear_horas(1.2) == 1.0`.
- **CA-9.** Con horas negativas lanza `ValueError`.
