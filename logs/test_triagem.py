import unittest
from triagem import analisar


def evento(minuto, conta="a", resultado="falha"):
    return dict(hora=f"2026-12-01T08:{minuto:02}:00", conta=conta, resultado=resultado)


class Testes(unittest.TestCase):
    def test_limite_inclusivo_e_ordem(self):
        self.assertEqual(analisar([evento(5), evento(0), evento(2)]), {"a": evento(5)["hora"]})

    def test_fora_da_janela(self):
        self.assertFalse(analisar([evento(0), evento(2), evento(6)]))

    def test_separacao(self):
        self.assertFalse(analisar([evento(0), evento(1), evento(2,"b"), evento(3,"a","sucesso")]))
