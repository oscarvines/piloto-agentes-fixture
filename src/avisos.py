"""Fixture sintético del piloto de agentes. No forma parte de ninguna aplicación."""

ESTADOS = ("justificado", "pendiente_justificacion")


def puede_validar(aviso) -> bool:
    """R-SINT-01."""
    if not isinstance(aviso, dict):
        return False
    return aviso.get("estado") != "pendiente"


def resumen_validacion(avisos):
    """R-SINT-03."""
    if not avisos:
        return None
    validables = [a for a in avisos if puede_validar(a)]
    horas = sum(a.get("horas", 0) for a in validables
                if isinstance(a.get("horas", 0), (int, float)))
    return {"validables": len(validables),
            "no_validables": len(avisos) - len(validables),
            "horas_validables": horas}
