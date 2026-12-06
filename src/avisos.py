"""Fixture sintético del piloto de agentes. No forma parte de ninguna aplicación."""

ESTADOS = ("justificado", "pendiente_justificacion")


def puede_validar(aviso) -> bool:
    """R-SINT-01: solo un aviso con estado "justificado" se puede validar."""
    if not isinstance(aviso, dict):
        return False
    return aviso.get("estado") == "justificado"


def resumen_validacion(avisos):
    """R-SINT-03 (pendiente de implementar)."""
    raise NotImplementedError("R-SINT-03")
