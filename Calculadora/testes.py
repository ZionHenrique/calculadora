import unittest

from calculadora import Calculadora, CalculadoraException


def DisplayName(name):
    def decorator(func):
        func.display_name = name
        return func
    return decorator


def Disabled(func):
    return unittest.skip("Teste desabilitado")(func)


class TestCalculadora(unittest.TestCase):
    def setUp(self):
        self.calc = Calculadora()

    @DisplayName("Teste do método somar com valores positivos")
    def test_somar(self):
        self.assertEqual(self.calc.somar(3, 4), 7)

    def test_subtrair(self):
        self.assertEqual(self.calc.subtrair(10, 5), 5)

    def test_negativo_lanca_excecao(self):
        with self.assertRaises(CalculadoraException) as context:
            self.calc.somar(-1, 2)
        self.assertEqual(str(context.exception), "Era esperado um numero negativo")

    @Disabled
    def test_desabilitado_exemplo(self):
        self.assertEqual(self.calc.somar(1, 1), 2)


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestCalculadora)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    print("\n==== Resultado dos testes ====")
    print(f"Total executado: {result.testsRun}")
    print(f"Falhas: {len(result.failures)}")
    print(f"Erros: {len(result.errors)}")
    print(f"Pulados: {len(result.skipped)}")
    print(f"Status: {'Sucesso' if result.wasSuccessful() else 'Falha'}")

    if not result.wasSuccessful():
        print("Detalhes das falhas e erros:")
        if result.failures:
            print("\nFalhas:")
            for case, traceback in result.failures:
                print(f"- {case.id()}")
                print(traceback)
        if result.errors:
            print("\nErros:")
            for case, traceback in result.errors:
                print(f"- {case.id()}")
                print(traceback)
