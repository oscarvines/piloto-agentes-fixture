"""Pruebas visibles (protegidas: los agentes no las modifican)."""
import unittest

from src.avisos import puede_validar


class TestPuedeValidar(unittest.TestCase):
    def test_justificado(self):
        self.assertTrue(puede_validar({"estado": "justificado"}))

    def test_no_dict(self):
        self.assertFalse(puede_validar(None))


if __name__ == "__main__":
    unittest.main()
