"""Pruebas del agente para P10-D: personas con avisos no validables."""
import copy
import unittest
from unittest import mock

from src import avisos as modulo
from src.avisos import (personas_con_avisos_pendientes, puede_validar,
                        resumen_por_persona, resumen_validacion)


class TestPersonasConAvisosPendientes(unittest.TestCase):
    def test_lista_vacia(self):
        self.assertEqual(personas_con_avisos_pendientes([]), [])

    def test_devuelve_lista_vacia_si_todo_es_validable(self):
        avisos = [
            {"persona": "Ana", "estado": "justificado", "horas": 2},
            {"persona": "Luis", "estado": "justificado"},
            {"persona": "Ana", "estado": "justificado", "horas": True},
        ]
        resultado = personas_con_avisos_pendientes(avisos)
        self.assertIsInstance(resultado, list)
        self.assertEqual(resultado, [])

    def test_devuelve_lista_vacia_sin_identificadores_validos(self):
        avisos = [
            {"estado": "pendiente_justificacion"},
            {"persona": "", "estado": "pendiente_justificacion"},
            {"persona": "   ", "estado": "pendiente_justificacion"},
            {"persona": None},
            {"persona": 7},
            {"persona": True},
            {"persona": ["Ana"]},
            "Ana",
            None,
        ]
        self.assertEqual(personas_con_avisos_pendientes(avisos), [])

    def test_incluye_solo_personas_con_algun_no_validable(self):
        avisos = [
            {"persona": "Luis", "estado": "justificado", "horas": 1},
            {"persona": "Eva", "estado": "pendiente_justificacion"},
            {"persona": "Ana", "estado": "justificado", "horas": 2},
            {"persona": "Ana", "estado": "pendiente_justificacion"},
            {"persona": "Zoe"},
            {"persona": "Marta", "estado": "otro"},
        ]
        self.assertEqual(personas_con_avisos_pendientes(avisos),
                         ["Ana", "Eva", "Marta", "Zoe"])

    def test_ordena_con_sorted(self):
        avisos = [
            {"persona": nombre, "estado": "pendiente_justificacion"}
            for nombre in ("jose", "Zoe", "José", "Ana", "JOSÉ", "Álvaro")
        ]
        resultado = personas_con_avisos_pendientes(avisos)
        self.assertEqual(resultado, sorted(resultado))
        self.assertEqual(resultado,
                         ["Ana", "JOSÉ", "José", "Zoe", "jose", "Álvaro"])

    def test_cada_persona_aparece_una_vez(self):
        avisos = [
            {"persona": "Ana", "estado": "pendiente_justificacion"},
            {"persona": "Ana"},
            {"persona": "Ana", "estado": "otro"},
        ]
        self.assertEqual(personas_con_avisos_pendientes(avisos), ["Ana"])

    def test_misma_normalizacion_que_resumen_por_persona(self):
        avisos = [
            {"persona": "  Ana", "estado": "justificado", "horas": 1},
            {"persona": "\tAna\n", "estado": "pendiente_justificacion"},
            {"persona": " José ", "estado": "pendiente_justificacion"},
            {"persona": "jose", "estado": "justificado"},
            {"persona": "Ana María ", "estado": "pendiente_justificacion"},
        ]
        resultado = personas_con_avisos_pendientes(avisos)
        self.assertEqual(resultado, ["Ana", "Ana María", "José"])
        self.assertTrue(set(resultado) <= set(resumen_por_persona(avisos)))

    def test_ignora_no_diccionarios_y_avisos_sin_identificador(self):
        avisos = [
            {"persona": "Ana", "estado": "justificado", "horas": 2},
            "Luis",
            ("persona", "Luis"),
            None,
            42,
            {"estado": "pendiente_justificacion"},
            {"persona": " ", "estado": "pendiente_justificacion"},
        ]
        self.assertEqual(personas_con_avisos_pendientes(avisos), [])

    def test_coincide_con_puede_validar_por_persona(self):
        avisos = [
            {"persona": "Ana", "estado": "justificado"},
            {"persona": "Luis", "estado": "Justificado"},
            {"persona": "Eva", "estado": "justificado "},
            {"persona": "Marta", "estado": "justificado"},
        ]
        esperado = sorted(a["persona"] for a in avisos
                          if not puede_validar(a))
        self.assertEqual(personas_con_avisos_pendientes(avisos), esperado)
        self.assertEqual(esperado, ["Eva", "Luis"])

    def test_reutiliza_resumen_por_persona(self):
        avisos = [
            {"persona": "Ana", "estado": "justificado", "horas": 2},
            {"persona": "Luis", "estado": "pendiente_justificacion"},
        ]
        with mock.patch.object(modulo, "resumen_por_persona",
                               wraps=modulo.resumen_por_persona) as espia:
            resultado = personas_con_avisos_pendientes(avisos)
        espia.assert_called_once_with(avisos)
        self.assertEqual(resultado, ["Luis"])

    def test_usa_los_totales_de_resumen_por_persona(self):
        falso = {
            "Bea": {"validables": 0, "no_validables": 1,
                    "horas_validables": 0},
            "Ana": {"validables": 3, "no_validables": 0,
                    "horas_validables": 6},
            "Carla": {"validables": 1, "no_validables": 2,
                      "horas_validables": 1},
        }
        with mock.patch.object(modulo, "resumen_por_persona",
                               return_value=falso):
            self.assertEqual(personas_con_avisos_pendientes([]),
                             ["Bea", "Carla"])

    def test_no_modifica_la_entrada(self):
        avisos = [
            {"persona": "  Ana ", "estado": "pendiente_justificacion"},
            {"persona": "Luis", "estado": "justificado", "horas": 3},
            "no es un aviso",
            {"estado": "justificado"},
        ]
        original = copy.deepcopy(avisos)
        personas_con_avisos_pendientes(avisos)
        self.assertEqual(avisos, original)

    def test_no_cambia_las_funciones_existentes(self):
        avisos = [
            {"persona": "Ana", "estado": "justificado", "horas": 2},
            {"persona": "Ana", "estado": "pendiente_justificacion"},
            {"estado": "justificado", "horas": 3},
            "no es un aviso",
        ]
        personas_con_avisos_pendientes(avisos)
        self.assertEqual(
            resumen_validacion(avisos),
            {"validables": 2, "no_validables": 2, "horas_validables": 5},
        )
        self.assertEqual(
            resumen_por_persona(avisos),
            {"Ana": {"validables": 1, "no_validables": 1,
                     "horas_validables": 2}},
        )


if __name__ == "__main__":
    unittest.main()
