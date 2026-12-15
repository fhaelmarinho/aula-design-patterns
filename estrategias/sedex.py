from estrategias.base import EstrategiaFrete

class FreteSEDEX(EstrategiaFrete):
    def calcular(self, peso: float) -> float:
        return 30.00 + (peso * 4.80)
