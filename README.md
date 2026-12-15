# Aula de Design Patterns - Padrão Strategy

Repositório com os códigos produzidos em aula para demonstrar a aplicação do padrão de projeto **Strategy** em Python, comparando uma implementação inicial baseada em condicionais (`if/elif`) com uma estrutura desacoplada e extensível.

## Estrutura do Projeto

```text
aula-design-patterns/
├── README.md
├── calculadora_frete.py
├── calculadora_frete_strategy.py
└── estrategias/
    ├── __init__.py
    ├── base.py
    ├── motoboy.py
    ├── pac.py
    └── sedex.py
```

- `calculadora_frete.py`: versão inicial sem o padrão Strategy, concentrando todas as regras de cálculo em `if/elif` dentro de `CalculadoraFrete`.
- `calculadora_frete_strategy.py`: versão refatorada com `CalculadoraFrete` atuando como contexto que recebe uma estratégia de frete, além de um exemplo de uso.
- `estrategias/base.py`: define o contrato abstrato `EstrategiaFrete` com o método `calcular(self, peso: float) -> float`.
- `estrategias/pac.py`: implementação `FretePAC`.
- `estrategias/sedex.py`: implementação `FreteSEDEX`.
- `estrategias/motoboy.py`: implementação `FreteMotoboy`.
- `estrategias/__init__.py`: arquivo de inicialização e exportação do pacote `estrategias`.

## Requisitos

- **Python 3.8 ou superior** (desenvolvido e testado em Python 3.12).
- Não há dependências externas; o projeto utiliza apenas a biblioteca padrão do Python (`abc`).

Para verificar a versão do Python instalada:

```bash
python3 --version
```

No Windows, caso o executável esteja registrado como `python`, utilize `python --version`.

## Como Executar

1. Acesse a pasta do repositório pelo terminal:

```bash
cd aula-design-patterns
```

2. Execute o exemplo com o padrão Strategy:

```bash
python3 calculadora_frete_strategy.py
```

No Windows:

```bash
python calculadora_frete_strategy.py
```

A execução imprimirá no terminal o valor calculado para o frete configurado no arquivo (`FretePAC` com peso `1.0`, resultando em `17.5`).

### Testando outras estratégias

Para testar `FreteSEDEX` ou `FreteMotoboy`, você pode alterar o import e a instância passada para `CalculadoraFrete` em `calculadora_frete_strategy.py`:

```python
from estrategias.sedex import FreteSEDEX

calc = CalculadoraFrete(FreteSEDEX())
valor = calc.calcular(1.0)
print(valor)
```

Ou executar diretamente via linha de comando:

```bash
python3 -c "from calculadora_frete_strategy import CalculadoraFrete; from estrategias.motoboy import FreteMotoboy; print(CalculadoraFrete(FreteMotoboy()).calcular(2.0))"
```

### Comparando com a versão inicial (`calculadora_frete.py`)

O arquivo `calculadora_frete.py` contém apenas a definição da classe `CalculadoraFrete` sem chamadas no escopo global. Para testá-lo pelo terminal:

```bash
python3 -c "from calculadora_frete import CalculadoraFrete; print(CalculadoraFrete().calcular('PAC', 1.0))"
```

## Adicionando uma Nova Estratégia

Seguindo o padrão Strategy e o Princípio Aberto/Fechado (OCP), para adicionar uma nova modalidade de frete:

1. Crie um novo arquivo dentro de `estrategias/` (por exemplo, `estrategias/retirada.py`).
2. Crie uma classe herdando de `EstrategiaFrete` (`from estrategias.base import EstrategiaFrete`) e implemente o método `calcular(self, peso: float) -> float`.
3. Passe uma instância dessa nova classe para `CalculadoraFrete`, sem precisar alterar a classe `CalculadoraFrete` nem as estratégias existentes.
