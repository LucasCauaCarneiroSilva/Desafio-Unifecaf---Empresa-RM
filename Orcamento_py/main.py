from models import Apartamento, Casa, Estudio
from budget import Orcamento

def main():
    print("=== Gerador de Orçamento de Aluguel - Imobiliária R.M ===")
    print("Tipos disponíveis: 1 - Apartamento | 2 - Casa | 3 - Estúdio")
    tipo = input("Digite o número correspondente ao tipo de imóvel: ").strip()

    if tipo == '1':
        prop = Apartamento()
        quartos = int(input("Número de quartos (1 ou 2): "))
        garagem = input("Possui vaga de garagem? (s/n): ").lower() == 's'
        criancas = input("Há crianças residindo? (s/n): ").lower() == 's'
        orc = Orcamento(prop, quartos=quartos, garagem=garagem, tem_criancas=criancas)
    elif tipo == '2':
        prop = Casa()
        quartos = int(input("Número de quartos (1 ou 2): "))
        garagem = input("Possui vaga de garagem? (s/n): ").lower() == 's'
        orc = Orcamento(prop, quartos=quartos, garagem=garagem)
    elif tipo == '3':
        prop = Estudio()
        vagas = int(input("Número de vagas de estacionamento desejadas (0, 1, 2 ou mais): "))
        orc = Orcamento(prop, vagas=vagas)
    else:
        print("Opção inválida.")
        return

    parcelas = int(input(f"Em quantas vezes deseja parcelar o contrato (1 a {Orcamento.MAX_PARCELAS_CONTRATO})? "))
    orc.exibir_orcamento(parcelas)

    gerar_csv = input("Deseja gerar arquivo CSV com as 12 parcelas do aluguel? (s/n): ").lower() == 's'
    if gerar_csv:
        orc.gerar_csv_12_parcelas()

if __name__ == "__main__":
    main()