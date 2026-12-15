class CalculadoraFrete:
    def calcular(self, tipo: str, peso: float):
        if tipo == "PAC":
            return 15.00 + (peso * 2.50)
        elif tipo == "SEDEX":
            return 30.00 + (peso * 4.80)
        elif tipo == "RETIRADA":
            return 0.00