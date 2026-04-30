class CalculadoraException(Exception):
    pass


class Calculadora:
    def _validar_numeros(self, a: int, b: int) -> None:
        if a < 0 or b < 0:
            raise CalculadoraException("Era esperado um numero negativo")

    def somar(self, a: int, b: int) -> int:
        self._validar_numeros(a, b)
        return a + b

    def subtrair(self, a: int, b: int) -> int:
        self._validar_numeros(a, b)
        return a - b


