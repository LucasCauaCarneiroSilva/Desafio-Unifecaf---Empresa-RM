from abc import ABC, abstractmethod
from enum import Enum
from typing import Optional

class TipoImovel(Enum):
    APARTAMENTO = "Apartamento"
    CASA = "Casa"
    ESTUDIO = "Estúdio"

class Propriedade(ABC):
    """Classe abstrata base para todos os tipos de imóveis."""

    def __init__(self, tipo: TipoImovel, valor_base: float):
        self.tipo = tipo.value
        self.valor_base = valor_base

    @abstractmethod
    def calcular_valor_mensal(self, **kwargs) -> float:
        """Calcula o valor mensal do aluguel conforme as regras específicas."""
        pass

    @staticmethod
    def aplicar_desconto(valor: float, percentual: float) -> float:
        """Aplica um desconto percentual sobre o valor."""
        return valor * (1 - percentual / 100)

    def descricao_regras(self) -> str:
        """Retorna uma breve descrição das regras de precificação."""
        return "Regras básicas de precificação não definidas."

class Apartamento(Propriedade):
    def __init__(self):
        super().__init__(TipoImovel.APARTAMENTO, 700.0)

    def calcular_valor_mensal(self, quartos: int = 1, garagem: bool = False,
                              tem_criancas: bool = True) -> float:
        if quartos not in (1, 2):
            raise ValueError("Apartamento: número de quartos deve ser 1 ou 2.")
        valor = self.valor_base
        if quartos == 2:
            valor += 200.0
        if garagem:
            valor += 300.0
        if not tem_criancas:
            valor = self.aplicar_desconto(valor, 5.0)
        return valor

    def descricao_regras(self) -> str:
        return (
            "Valor base: R$ 700,00\n"
            "+ R$ 200,00 para 2 quartos\n"
            "+ R$ 300,00 para vaga de garagem\n"
            "Desconto de 5% se não houver crianças"
        )

class Casa(Propriedade):
    def __init__(self):
        super().__init__(TipoImovel.CASA, 900.0)

    def calcular_valor_mensal(self, quartos: int = 1, garagem: bool = False) -> float:
        if quartos not in (1, 2):
            raise ValueError("Casa: número de quartos deve ser 1 ou 2.")
        valor = self.valor_base
        if quartos == 2:
            valor += 250.0
        if garagem:
            valor += 300.0
        return valor

    def descricao_regras(self) -> str:
        return (
            "Valor base: R$ 900,00\n"
            "+ R$ 250,00 para 2 quartos\n"
            "+ R$ 300,00 para vaga de garagem"
        )

class Estudio(Propriedade):
    def __init__(self):
        super().__init__(TipoImovel.ESTUDIO, 1200.0)

    def calcular_valor_mensal(self, vagas: int = 0) -> float:
        if vagas < 0:
            raise ValueError("Estúdio: número de vagas não pode ser negativo.")
        valor = self.valor_base
        if vagas >= 1:
            valor += 250.0
        if vagas > 2:
            valor += (vagas - 2) * 60.0
        return valor

    def descricao_regras(self) -> str:
        return (
            "Valor base: R$ 1200,00\n"
            "+ R$ 250,00 para 1 ou 2 vagas\n"
            "+ R$ 60,00 por vaga adicional acima de 2"
        )