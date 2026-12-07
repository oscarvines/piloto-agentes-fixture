"""Fixture sintético del piloto de agentes. No forma parte de ninguna aplicación."""

ESTADOS = ("justificado", "pendiente_justificacion")


def puede_validar(aviso) -> bool:
    """R-SINT-01."""
    if not isinstance(aviso, dict):
        return False
    return aviso.get("estado") == "justificado"


def _horas(aviso):
    """CA-5: solo int y float cuentan; un booleano o un valor ausente cuenta 0."""
    horas = aviso.get("horas")
    if isinstance(horas, bool) or not isinstance(horas, (int, float)):
        return 0
    return horas


def resumen_validacion(avisos):
    """R-SINT-03."""
    validables = [a for a in avisos if puede_validar(a)]
    horas = sum(_horas(a) for a in validables)
    return {"validables": len(validables),
            "no_validables": len(avisos) - len(validables),
            "horas_validables": horas}
