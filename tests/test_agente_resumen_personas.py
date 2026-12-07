"""Pruebas del agente para P10-C: resumen de avisos por persona."""
import copy
import unittest
from unittest import mock

from src import avisos as modulo
from src.avisos import resumen_por_persona, resumen_validacion

VACIO = {"validables": 0, "no_validables": 0, "horas_validables": 0}


class TestResumenPorPersona(unittest.TestCase):
    def test_lista_vacia(self):
        self.assertEqual(resumen_por_persona([]), {})

    def test_sin_identificadores_validos(self):
        avisos = [
            {"estado": "justificado", "horas": 3},
            {"persona": "", "estado": "justificado"},
            {"persona": "   ", "estado": "justificado"},
            {"persona": "\t\n", "estado": "justificado"},
            {"persona": None, "estado": "justificado"},
            {"persona": 7, "estado": "justificado"},
            {"persona": True, "estado": "justificado"},
            {"persona": ["Ana"], "estado": "justificado"},
            "Ana",
            None,
        ]
        self.assertEqual(resumen_por_persona(avisos), {})

    def test_agrupa_con_los_totales_de_resumen_validacion(self):
        avisos = [
            {"persona": "Ana", "estado": "justificado", "horas": 2},
            {"persona": "Luis", "estado": "justificado", "horas": 1.5},
            {"persona": "Ana", "estado": "pendiente_justificacion", "horas": 5},
            {"persona": "Ana", "estado": "justificado", "horas": 3},
            {"persona": "Luis", "estado": "justificado", "horas": True},
        ]
        self.assertEqual(
            resumen_por_persona(avisos),
            {
                "Ana": {"validables": 2, "no_validables": 1,
                        "horas_validables": 5},
                "Luis": {"validables": 2, "no_validables": 0,
                         "horas_validables": 1.5},
            },
        )

    def test_cada_valor_coincide_con_resumen_validacion_de_sus_avisos(self):
        de_ana = [
            {"persona": "Ana", "estado": "justificado", "horas": 4},
            {"persona": "Ana"},
            {"persona": "Ana", "estado": "justificado", "horas": "3"},
        ]
        resumen = resumen_por_persona(de_ana + [{"persona": "Eva"}])
        self.assertEqual(resumen["Ana"], resumen_validacion(de_ana))
        self.assertEqual(set(resumen["Ana"]),
                         {"validables", "no_validables", "horas_validables"})

    def test_incluye_personas_solo_con_no_validables(self):
        avisos = [
            {"persona": "Eva", "estado": "pendiente_justificacion", "horas": 8},
            {"persona": "Eva"},
        ]
        self.assertEqual(
            resumen_por_persona(avisos),
            {"Eva": {"validables": 0, "no_validables": 2,
                     "horas_validables": 0}},
        )

    def test_recorta_espacios_y_une_variantes(self):
        avisos = [
            {"persona": "  Ana", "estado": "justificado", "horas": 1},
            {"persona": "Ana  ", "estado": "justificado", "horas": 2},
            {"persona": "\tAna\n", "estado": "pendiente_justificacion"},
            {"persona": "Ana María", "estado": "justificado", "horas": 4},
        ]
        resumen = resumen_por_persona(avisos)
        self.assertEqual(set(resumen), {"Ana", "Ana María"})
        self.assertEqual(
            resumen["Ana"],
            {"validables": 2, "no_validables": 1, "horas_validables": 3},
        )

    def test_conserva_mayusculas_y_acentos(self):
        avisos = [
            {"persona": "José", "estado": "justificado", "horas": 1},
            {"persona": "jose", "estado": "justificado", "horas": 2},
            {"persona": "JOSÉ", "estado": "justificado", "horas": 4},
            {"persona": " José ", "estado": "justificado", "horas": 8},
        ]
        resumen = resumen_por_persona(avisos)
        self.assertEqual(set(resumen), {"José", "jose", "JOSÉ"})
        self.assertEqual(resumen["José"]["horas_validables"], 9)
        self.assertEqual(resumen["jose"]["horas_validables"], 2)
        self.assertEqual(resumen["JOSÉ"]["horas_validables"], 4)

    def test_ignora_no_diccionarios_y_avisos_sin_identificador(self):
        avisos = [
            {"persona": "Ana", "estado": "justificado", "horas": 2},
            "Ana",
            ("persona", "Ana"),
            None,
            42,
            {"estado": "justificado", "horas": 100},
            {"persona": " ", "estado": "pendiente_justificacion"},
        ]
        self.assertEqual(
            resumen_por_persona(avisos),
            {"Ana": {"validables": 1, "no_validables": 0,
                     "horas_validables": 2}},
        )

    def test_no_modifica_la_entrada(self):
        avisos = [
            {"persona": "  Ana ", "estado": "justificado", "horas": 2},
            {"persona": "Luis", "estado": "pendiente_justificacion"},
            "no es un aviso",
            {"estado": "justificado"},
        ]
        original = copy.deepcopy(avisos)
        resumen_por_persona(avisos)
        self.assertEqual(avisos, original)

    def test_reutiliza_resumen_validacion(self):
        avisos = [
            {"persona": "Ana", "estado": "justificado", "horas": 2},
            {"persona": "Luis", "estado": "justificado", "horas": 1},
            {"persona": "Ana", "estado": "pendiente_justificacion"},
        ]
        with mock.patch.object(modulo, "resumen_validacion",
                               wraps=modulo.resumen_validacion) as espia:
            resumen = resumen_por_persona(avisos)
        self.assertEqual(espia.call_count, 2)
        self.assertEqual(resumen["Ana"]["validables"], 1)

    def test_no_cambia_resumen_validacion_global(self):
        avisos = [
            {"persona": "Ana", "estado": "justificado", "horas": 2},
            {"estado": "justificado", "horas": 3},
            "no es un aviso",
        ]
        self.assertEqual(
            resumen_validacion(avisos),
            {"validables": 2, "no_validables": 1, "horas_validables": 5},
        )
        self.assertEqual(resumen_validacion([]), VACIO)


if __name__ == "__main__":
    unittest.main()
