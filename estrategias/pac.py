from estrategias.base import EstrategiaFrete

class FretePAC(EstrategiaFrete):
    def calcular(self, peso: float) -> float:
        return 15.00 + (peso * 2.50)
