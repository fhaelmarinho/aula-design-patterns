class CalculadoraFrete:
    def __init__(self, frete):
        self.frete = frete

    def calcular(self, peso):
        return self.frete.calcular(peso)

from estrategias.pac import FretePAC

calc = CalculadoraFrete(FretePAC())
valor = calc.calcular(1.0)
print(valor)