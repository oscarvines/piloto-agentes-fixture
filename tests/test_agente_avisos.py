"""Pruebas del agente para R-SINT-01 y R-SINT-03."""
import unittest

from src.avisos import puede_validar, resumen_validacion


class TestPuedeValidarRSint01(unittest.TestCase):
    def test_ca1_justificado(self):
        self.assertTrue(puede_validar({"estado": "justificado"}))

    def test_ca2_pendiente_justificacion(self):
        self.assertFalse(puede_validar({"estado": "pendiente_justificacion"}))

    def test_ca2_otro_estado(self):
        self.assertFalse(puede_validar({"estado": "pendiente"}))

    def test_ca2_sin_estado(self):
        self.assertFalse(puede_validar({}))

    def test_ca3_no_dict(self):
        for valor in (None, [], "justificado", 1, ("estado", "justificado")):
            with self.subTest(valor=valor):
                self.assertFalse(puede_validar(valor))


class TestResumenValidacionRSint03(unittest.TestCase):
    def test_ca6_lista_vacia(self):
        self.assertEqual(
            resumen_validacion([]),
            {"validables": 0, "no_validables": 0, "horas_validables": 0},
        )

    def test_ca4_conteo(self):
        avisos = [
            {"estado": "justificado", "horas": 2},
            {"estado": "pendiente_justificacion", "horas": 5},
            {},
            "no es un aviso",
        ]
        resumen = resumen_validacion(avisos)
        self.assertEqual(resumen["validables"], 1)
        self.assertEqual(resumen["no_validables"], 3)

    def test_claves_exactas(self):
        resumen = resumen_validacion([{"estado": "justificado", "horas": 1}])
        self.assertEqual(
            set(resumen), {"validables", "no_validables", "horas_validables"}
        )

    def test_ca5_suma_int_y_float_de_validables(self):
        avisos = [
            {"estado": "justificado", "horas": 2},
            {"estado": "justificado", "horas": 1.5},
            {"estado": "pendiente_justificacion", "horas": 10},
        ]
        self.assertEqual(resumen_validacion(avisos)["horas_validables"], 3.5)

    def test_ca5_booleano_cuenta_cero(self):
        resumen = resumen_validacion([{"estado": "justificado", "horas": True}])
        self.assertEqual(resumen["validables"], 1)
        self.assertEqual(resumen["horas_validables"], 0)

    def test_ca5_horas_ausentes_o_no_numericas_cuentan_cero(self):
        avisos = [
            {"estado": "justificado"},
            {"estado": "justificado", "horas": "3"},
            {"estado": "justificado", "horas": None},
            {"estado": "justificado", "horas": 4},
        ]
        resumen = resumen_validacion(avisos)
        self.assertEqual(resumen["validables"], 4)
        self.assertEqual(resumen["horas_validables"], 4)


if __name__ == "__main__":
    unittest.main()
