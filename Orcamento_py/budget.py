import csv
from datetime import datetime
from models import Propriedade

class Orcamento:
    CONTRATO_VALOR = 2000.0
    MAX_PARCELAS_CONTRATO = 5

    def __init__(self, propriedade: Propriedade, **kwargs):
        self.propriedade = propriedade
        self.kwargs = kwargs
        self.valor_mensal = self.propriedade.calcular_valor_mensal(**kwargs)

    def valor_parcela_contrato(self, parcelas: int = 1) -> float:
        if parcelas < 1 or parcelas > self.MAX_PARCELAS_CONTRATO:
            raise ValueError(f"Número de parcelas deve ser entre 1 e {self.MAX_PARCELAS_CONTRATO}")
        return self.CONTRATO_VALOR / parcelas

    def resumo_texto(self, parcelas_contrato: int = 1) -> str:
        """Retorna uma string formatada com o resumo do orçamento."""
        parcela = self.valor_parcela_contrato(parcelas_contrato)
        linhas = [
            "--- ORÇAMENTO GERADO ---",
            f"Tipo de imóvel: {self.propriedade.tipo}",
            f"Valor mensal do aluguel: R$ {self.valor_mensal:.2f}",
            f"Valor do contrato (R$ {self.CONTRATO_VALOR:.2f}) em {parcelas_contrato}x de R$ {parcela:.2f}",
            "------------------------"
        ]
        return "\n".join(linhas)

    def gerar_csv_12_parcelas(self, nome_arquivo: str = "parcelas_aluguel.csv") -> str:
        """Gera arquivo CSV com 12 parcelas e retorna o caminho do arquivo."""
        with open(nome_arquivo, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(["Mes", "Valor (R$)"])
            for mes in range(1, 13):
                writer.writerow([f"Mes {mes}", f"{self.valor_mensal:.2f}"])
        return nome_arquivo