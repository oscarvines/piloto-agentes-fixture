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


def _persona(aviso):
    """Identificador de persona recortado, o None si no es texto no vacío."""
    persona = aviso.get("persona")
    if not isinstance(persona, str):
        return None
    persona = persona.strip()
    return persona or None


def resumen_por_persona(avisos):
    """P10-C: resumen_validacion de los avisos de cada persona.

    Agrupa por el campo "persona" (recortado, sin cambiar mayúsculas ni
    acentos) e ignora los elementos que no son diccionarios y los avisos sin
    identificador válido. No modifica la entrada.
    """
    grupos = {}
    for aviso in avisos:
        if not isinstance(aviso, dict):
            continue
        persona = _persona(aviso)
        if persona is None:
            continue
        grupos.setdefault(persona, []).append(aviso)
    return {persona: resumen_validacion(grupo)
            for persona, grupo in grupos.items()}
