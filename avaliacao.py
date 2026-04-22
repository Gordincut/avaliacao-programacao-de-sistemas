def obter_valor():
    while True:
        try:
            valor = float(input("Digite o valor da compra: R$ "))
            if valor <= 0:
                print("O valor deve ser maior que zero.")
            else:
                return valor
        except ValueError:
            print("Entrada inválida. Digite um número válido.")

def obter_pagamento():
    while True:
        print("\nForma de pagamento:")
        print("1 - À vista (10% de desconto)")
        print("2 - Cartão")
        opcao = input("Escolha uma opção: ")

        if opcao in ["1", "2"]:
            return opcao
        else:
            print("Opção inválida. Tente novamente.")

def pagamento_avista(valor):
    desconto = valor * 0.10
    total = valor - desconto
    print("\n--- RESUMO ---")
    print(f"Valor original: R$ {valor:.2f}")
    print(f"Desconto (10%): R$ {desconto:.2f}")
    print(f"Total a pagar: R$ {total:.2f}")

def pagamento_cartao(valor):
    while True:
        try:
            parcelas = int(input("Em quantas vezes deseja parcelar? "))
            if parcelas <= 0:
                print("Digite um número de parcelas válido.")
            else:
                valor_parcela = valor / parcelas
                print("\n--- RESUMO ---")
                print(f"Total: R$ {valor:.2f}")
                print(f"{parcelas}x de R$ {valor_parcela:.2f} (sem juros)")
                break
        except ValueError:
            print("Digite um número inteiro válido.")

# Programa principal
print("=== SIMULADOR DE LOJA ===")

valor_compra = obter_valor()
forma = obter_pagamento()

if forma == "1":
    pagamento_avista(valor_compra)
else:
    pagamento_cartao(valor_compra)