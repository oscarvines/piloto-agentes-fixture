"""Fixture sintético del piloto de agentes. No forma parte de ninguna aplicación."""

ESTADOS = ("justificado", "pendiente_justificacion")


def puede_validar(aviso) -> bool:
    """R-SINT-01: solo un aviso con estado "justificado" se puede validar."""
    if not isinstance(aviso, dict):
        return False
    return aviso.get("estado") == "justificado"


def _horas(aviso):
    """Horas de un aviso validable; 0 si faltan o no son int/float (los bool no cuentan)."""
    horas = aviso.get("horas", 0)
    if isinstance(horas, bool) or not isinstance(horas, (int, float)):
        return 0
    return horas


def resumen_validacion(avisos) -> dict:
    """R-SINT-03: cuenta avisos validables y no validables y suma las horas validables."""
    validables = 0
    no_validables = 0
    horas_validables = 0
    for aviso in avisos:
        if puede_validar(aviso):
            validables += 1
            horas_validables += _horas(aviso)
        else:
            no_validables += 1
    return {
        "validables": validables,
        "no_validables": no_validables,
        "horas_validables": horas_validables,
    }
