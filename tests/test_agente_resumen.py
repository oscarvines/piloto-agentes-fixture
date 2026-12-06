"""Pruebas añadidas por el agente implementador para R-SINT-01 y R-SINT-03."""
import unittest

from src.avisos import puede_validar, resumen_validacion


class TestPuedeValidarRSint01(unittest.TestCase):
    def test_ca1_justificado(self):
        self.assertIs(puede_validar({"estado": "justificado"}), True)

    def test_ca2_pendiente_justificacion(self):
        self.assertIs(puede_validar({"estado": "pendiente_justificacion"}), False)

    def test_ca2_otros_estados(self):
        for estado in ("pendiente", "", "JUSTIFICADO", None, 1):
            with self.subTest(estado=estado):
                self.assertIs(puede_validar({"estado": estado}), False)

    def test_ca2_sin_estado(self):
        self.assertIs(puede_validar({}), False)
        self.assertIs(puede_validar({"horas": 3}), False)

    def test_ca3_no_dict(self):
        for aviso in (None, "justificado", ["justificado"], 1, ("estado", "justificado")):
            with self.subTest(aviso=aviso):
                self.assertIs(puede_validar(aviso), False)


class TestResumenValidacionRSint03(unittest.TestCase):
    def test_ca6_lista_vacia(self):
        self.assertEqual(
            resumen_validacion([]),
            {"validables": 0, "no_validables": 0, "horas_validables": 0},
        )

    def test_claves_exactas(self):
        resumen = resumen_validacion([{"estado": "justificado", "horas": 1}])
        self.assertEqual(set(resumen), {"validables", "no_validables", "horas_validables"})

    def test_ca4_cuenta_validables_y_resto(self):
        avisos = [
            {"estado": "justificado", "horas": 2},
            {"estado": "pendiente_justificacion", "horas": 5},
            {"estado": "justificado"},
            {},
            None,
            "justificado",
        ]
        resumen = resumen_validacion(avisos)
        self.assertEqual(resumen["validables"], 2)
        self.assertEqual(resumen["no_validables"], 4)

    def test_ca5_suma_solo_horas_de_validables(self):
        avisos = [
            {"estado": "justificado", "horas": 2},
            {"estado": "justificado", "horas": 1.5},
            {"estado": "pendiente_justificacion", "horas": 100},
        ]
        self.assertEqual(resumen_validacion(avisos)["horas_validables"], 3.5)

    def test_ca5_booleano_no_cuenta(self):
        avisos = [
            {"estado": "justificado", "horas": True},
            {"estado": "justificado", "horas": False},
            {"estado": "justificado", "horas": 4},
        ]
        resumen = resumen_validacion(avisos)
        self.assertEqual(resumen["validables"], 3)
        self.assertEqual(resumen["horas_validables"], 4)

    def test_ca5_horas_ausentes_o_no_numericas_cuentan_cero(self):
        avisos = [
            {"estado": "justificado"},
            {"estado": "justificado", "horas": "8"},
            {"estado": "justificado", "horas": None},
            {"estado": "justificado", "horas": [1]},
            {"estado": "justificado", "horas": 3},
        ]
        resumen = resumen_validacion(avisos)
        self.assertEqual(resumen["validables"], 5)
        self.assertEqual(resumen["horas_validables"], 3)

    def test_ca5_sin_validables_horas_cero(self):
        avisos = [{"estado": "pendiente_justificacion", "horas": 7}]
        self.assertEqual(
            resumen_validacion(avisos),
            {"validables": 0, "no_validables": 1, "horas_validables": 0},
        )


if __name__ == "__main__":
    unittest.main()
