from estrategias.base import EstrategiaFrete

class FreteMotoboy(EstrategiaFrete):
    def calcular(self, peso: float) -> float:
            return 12.00 + (peso * 1.50)
    